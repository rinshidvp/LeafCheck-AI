from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import LeafScan
from .ml_model import screen_tomato_leaf


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    error = None
    success = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm = request.POST.get('confirm_password', '')

        if not username or not password:
            error = 'Username and password are required.'
        elif password != confirm:
            error = 'Passwords do not match.'
        elif len(password) < 6:
            error = 'Password must be at least 6 characters.'
        elif User.objects.filter(username=username).exists():
            error = f'Username "{username}" is already taken.'
        else:
            User.objects.create_user(username=username, email=email, password=password)
            success = 'Account created! You can now log in.'
    return render(request, 'register.html', {'error': error, 'success': success})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        error = 'Invalid credentials. Please try again.'
    return render(request, 'login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def dashboard_view(request):
    conditions = ['Early Blight', 'Late Blight', 'Healthy', 'Uncertain']
    statuses = ['Needs Inspection', 'Expert Referral', 'Cleared']
    zones = LeafScan.objects.values_list('field_zone', flat=True).distinct().order_by('field_zone')
    return render(request, 'dashboard.html', {
        'conditions': conditions,
        'statuses': statuses,
        'zones': zones,
    })


@login_required(login_url='login')
def scan_leaf_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST request required.'}, status=405)

    leaf_photo = request.FILES.get('leaf_photo')
    plant_id = request.POST.get('plant_id', '').strip()
    field_zone = request.POST.get('field_zone', '').strip()

    if not leaf_photo or not plant_id or not field_zone:
        return JsonResponse({'error': 'Plant ID, Field Zone, and Leaf Photo are required.'}, status=400)

    scan = LeafScan.objects.create(
        user=request.user,
        plant_id=plant_id,
        field_zone=field_zone,
        image=leaf_photo,
        predicted_label='Uncertain',
        confidence=0.0,
        review_status='Expert Referral',
    )

    result = screen_tomato_leaf(scan.image.path)
    scan.predicted_label = result['predicted_label']
    scan.confidence = result['confidence']
    scan.review_status = result['review_status']
    scan.save()

    return JsonResponse({
        'id': scan.id,
        'plant_id': scan.plant_id,
        'field_zone': scan.field_zone,
        'predicted_label': scan.predicted_label,
        'closest_match': result['closest_match'],
        'confidence': scan.confidence,
        'review_status': scan.review_status,
        'recommendation': result['recommendation'],
        'scanned_at': scan.scanned_at.strftime('%Y-%m-%d %H:%M'),
    })


@login_required(login_url='login')
def get_scans_api(request):
    condition = request.GET.get('condition', '').strip()
    zone = request.GET.get('zone', '').strip()
    status = request.GET.get('status', '').strip()

    qs = LeafScan.objects.all()
    if condition:
        qs = qs.filter(predicted_label=condition)
    if zone:
        qs = qs.filter(field_zone=zone)
    if status:
        qs = qs.filter(review_status=status)

    results = []
    for obj in qs:
        results.append({
            'id': obj.id,
            'plant_id': obj.plant_id,
            'field_zone': obj.field_zone,
            'predicted_label': obj.predicted_label,
            'confidence': obj.confidence,
            'review_status': obj.review_status,
            'scanned_at': obj.scanned_at.strftime('%Y-%m-%d %H:%M'),
        })

    return JsonResponse({'data': results, 'count': len(results)})
