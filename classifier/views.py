from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth import authenticate
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import UploadedImage
from ml_model.predict import predict_image
from ml_model.detect import detect_objects
from django.core.files.base import ContentFile
from io import BytesIO
from PIL import Image


def home(request):
    return render(request, 'home.html')

def register(request):

    if request.method == 'POST':

        # form = UserCreationForm(request.POST)


        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('dashboard')

    else:

        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            return render(
                request,
                'login.html',
                {'error': 'Invalid username or password'}
            )

    return render(request, 'login.html')


@login_required
def dashboard(request):

    images = UploadedImage.objects.filter(
        user=request.user
    ).order_by('-uploaded_at')

    return render(
        request,
        'dashboard.html',
        {'images': images}
    )


def user_logout(request):

    logout(request)

    return redirect('login')


@login_required
def upload_image(request):

    if request.method == 'POST':

        image = request.FILES.get('image')

        if image:

            # Save uploaded image
            uploaded = UploadedImage.objects.create(
                user=request.user,
                image=image
            )

            image_path = uploaded.image.path

            # --------------------------------
            # 1. IMAGE CLASSIFICATION
            # --------------------------------

            classification_results = predict_image(image_path)

            class_id, class_name, confidence = classification_results[0]

            uploaded.predicted_class = class_name

            uploaded.confidence = float(confidence * 100)

            # --------------------------------
            # 2. OBJECT DETECTION
            # --------------------------------

            detection_results = detect_objects(image_path)

            detected_objects = []

            for result in detection_results:

                for box in result.boxes:

                    class_id = int(box.cls[0])

                    object_name = result.names[class_id]

                    confidence = float(box.conf[0]) * 100

                    detected_objects.append({
                        'object': object_name,
                        'confidence': round(confidence, 2)
                    })

                # Generate bounding box image
                annotated_image = result.plot()

                # Convert BGR to RGB
                annotated_image = annotated_image[:, :, ::-1]
 
                # Convert to image file
                output_image = Image.fromarray(annotated_image)

                image_buffer = BytesIO()

                output_image.save(
                    image_buffer,
                    format='JPEG'
                )

                # Save detection image
                uploaded.detection_image.save(
                    f'detected_{uploaded.id}.jpg',
                    ContentFile(image_buffer.getvalue()),
                    save=False
                )

            # --------------------------------
            # 3. SAVE RESULTS IN DATABASE
            # --------------------------------

            uploaded.detection_results = detected_objects

            uploaded.save()

            return redirect('dashboard')

    return render(request, 'upload_image.html')
