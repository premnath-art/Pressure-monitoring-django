
from django.shortcuts import render
from .models import Comment


def comments_view(request):
    comments = Comment.objects.all()
    return render(request, 'comments.html', {'comments': comments})


def pressure_trend(request):
    comments = Comment.objects.all()

    labels = []
    data = []

    for c in comments:
        labels.append(c.patient_name)
        data.append(c.pressure_value)

    context = {
        'labels': labels,
        'data': data
    }

    return render(request, 'trend.html', context)
from django.shortcuts import render
from .models import Comment


def comments_view(request):
    comments = Comment.objects.all()
    return render(request, 'comments.html', {'comments': comments})


def pressure_trend(request):
    comments = Comment.objects.all()

    labels = []
    data = []

    for c in comments:
        labels.append(c.patient_name)
        data.append(c.pressure_value)

    context = {
        'labels': labels,
        'data': data
    }

    return render(request, 'trend.html', context)


# ADD THIS AT THE BOTTOM
def heatmap_view(request):
    return render(request, 'heatmap.html')
def pressure_alert(request):
    comments = Comment.objects.all()

    alert_message = None

    for c in comments:
        if c.pressure_value > 80:
            alert_message = "⚠️ Warning: Pressure too high! Please change your sitting position."

    return render(request, 'alert.html', {'alert_message': alert_message})
def pressure_alert(request):
    comments = Comment.objects.all()

    alert_message = None

    for c in comments:
        if c.pressure_value > 80:
            alert_message = "⚠️ Pressure too high! Please change your sitting position."

    return render(request, 'alert.html', {'alert_message': alert_message})