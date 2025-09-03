from django.contrib import messages
from django.shortcuts import render ,redirect
from django.http import HttpResponse
from Api.models import Event, Participant, Category
from django.db.models import Count , Q , Max ,Min , Avg 
from django.utils import timezone

def home(request):
    events = Event.objects.select_related('category').prefetch_related('participants').all().order_by('-date')[:6]
    fast_event = Event.objects.filter(date__gte=timezone.now()).order_by('date').select_related('category').prefetch_related('participants').first()
    if fast_event:
        time_difference = fast_event.date - timezone.now()
        days = time_difference.days
        total_seconds = time_difference.seconds
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
    else:
        days, hours, minutes, seconds = 0, 0, 0, 0
    return render(request, 'index.html', {'events': events,'days': days, 'fast_event': fast_event, 'hours': hours, 'minutes': minutes, 'seconds': seconds})


# Dashboard View
def dashboard(request):
    # Filtering
    category_id = request.GET.get('category')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    events_qs = Event.objects.select_related('category').prefetch_related('participants').all()
    if category_id:
        events_qs = events_qs.filter(category_id=category_id)
    if start_date and end_date:
        events_qs = events_qs.filter(date__range=[start_date, end_date])
    events = events_qs.order_by('date')

    total_events = events.count()
    complete_events = events.filter(date__lt=timezone.now())
    upcoming_events = events.filter(date__gte=timezone.now())
    participants = Participant.objects.all().order_by('id')
    categories = Category.objects.all().order_by('id')
    todays_events = events.filter(date__date=timezone.now().date())
    # Aggregate: total participants across all events
    from django.db.models import Count
    total_participants = Participant.objects.count()
    total_event_participants = Event.objects.aggregate(total=Count('participants', distinct=True))['total']

    context = {
        'events': events,
        'todays_events': todays_events,
        'participants': participants,
        'categories': categories,
        'complete_events': complete_events,
        'upcoming_events': upcoming_events,
        'total_events': total_events,
        'total_participants': total_participants,
        'total_event_participants': total_event_participants,
        'selected_category': category_id,
        'start_date': start_date,
        'end_date': end_date,
    }
    return render(request, "dashboard.html", context)

# Event Detail
def event_detail(request, id):
    event = Event.objects.get(id=id)
    return render(request, "index.html", {"event": event})

# Create Event
def create_event(request):
    participants = Participant.objects.all()
    categories = Category.objects.all()
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        datetime_val = request.POST.get("datetime")
        location = request.POST.get("location")
        category_id = request.POST.get("category")
        participants_ids = request.POST.getlist("participants")
        image = request.FILES.get("image")
        if name and description and datetime_val and location and category_id and image:
            try:
                category = Category.objects.get(id=category_id)
                if not Event.objects.filter(name=name).exists():
                    event = Event.objects.create(
                        name=name,
                        description=description,
                        date=datetime_val,
                        location=location,
                        category=category,
                        img=image
                    )
                    event.participants.set(participants_ids)
                    messages.success(request, "Event created successfully.")
                else:
                    messages.error(request, "Event with this name already exists.")
            except Exception as e:
                messages.error(request, f"Error creating event: {e}")
        else:
            messages.error(request, "All fields are required.")
    return render(request, "event.html", {
        "participants": participants,
        "categories": categories,
        "event": None,
        "selected_participants": [],
    })


#update Event
def update_event(request, event_id):
    event = Event.objects.get(id=event_id)
    participants = Participant.objects.all()
    categories = Category.objects.all()
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        datetime_val = request.POST.get("datetime")
        location = request.POST.get("location")
        category_id = request.POST.get("category")
        participants_ids = request.POST.getlist("participants")
        image = request.FILES.get("image")

        if name and description and datetime_val and location and category_id:
            try:
                category = Category.objects.get(id=category_id)
                event.name = name
                event.description = description
                event.date = datetime_val
                event.location = location
                event.category = category
                if image:
                    event.img = image
                event.save()
                event.participants.set(participants_ids)
                messages.success(request, "Event updated successfully.")
                return redirect("dashboard")
            except Exception as e:
                messages.error(request, f"Error updating event: {e}")
        else:
            messages.error(request, "All fields are required.")
    # Pre-select participants and category for the form
    selected_participants = event.participants.values_list('id', flat=True)
    return render(request, "event.html", {
        "event": event,
        "participants": participants,
        "categories": categories,
        "selected_participants": selected_participants,
    })


def delete_event(request, id):
    event = Event.objects.get(id=id)
    if request.method == "POST":
        event.delete()
        messages.success(request, "Event deleted successfully.")
        return redirect("dashboard")
    return render(request, "dashboard.html", {"event": event})


# Create Participant
def create_participant(request):
    events = Event.objects.all()
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        events_id = request.POST.getlist("events")
        if name and email:
            if not Participant.objects.filter(email=email).exists():
                participant = Participant.objects.create(name=name, email=email)
                if events_id:
                    participant.events.set(events_id)
                messages.success(request, "Participant created successfully.")
            else:
                messages.error(request, "Participant with this email already exists.")
        else:
            messages.error(request, "Name and email are required.")
    return render(request, "participant.html", {"events": events, "messages": messages.get_messages(request)})


def update_participant(request, participant_id):
    try:
        participant = Participant.objects.get(id=participant_id)
    except Participant.DoesNotExist:
        messages.error(request, "Participant not found.")
        return redirect("dashboard")
    
    events = Event.objects.all()
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        events_id = request.POST.getlist("events")
        if name and email:
            if not Participant.objects.filter(email=email).exclude(id=participant_id).exists():
                participant.name = name
                participant.email = email
                participant.save()
                if events_id:
                    participant.events.set(events_id)
                else:
                    participant.events.clear()
                messages.success(request, "Participant updated successfully.")
            else:
                messages.error(request, "Participant with this email already exists.")
        else:
            messages.error(request, "Name and email are required.")
    else:
        name = participant.name
        email = participant.email
    return render(request, "participant.html", {
        "name": name, 
        "email": email, 
        "participant": participant, 
        "events": events, 
        "messages": messages.get_messages(request)
    })

# Delete Participant
def delete_participant(request, id):
    participant = Participant.objects.get(id=id)
    if request.method == "POST":
        participant.delete()
        messages.success(request, "Participant deleted successfully.")
    return redirect("dashboard")

# Create Category
def create_category(request):
    categories = Category.objects.all().order_by('id')
    name = ''
    description = ''
    if request.method == "POST":
        name = request.POST.get("name", "")
        description = request.POST.get("description", "")
        if name and description:
            if not Category.objects.filter(name=name).exists():
                Category.objects.create(name=name, description=description)
                messages.success(request, "Category created successfully.")
                name = ''
                description = ''
            else:
                messages.error(request, "Category with this name already exists.")
        else:
            messages.error(request, "Name and description are required.")
    return render(request, "category.html", {
        "messages": messages.get_messages(request),
        "categories": categories,
        "name": name,
        "description": description,
    })

# Update Category
def update_category(request, category_id):
    category = Category.objects.get(id=category_id)
    name = category.name
    description = category.description
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        if name and description:
            if not Category.objects.filter(name=name).exclude(id=category_id).exists():
                category.name = name
                category.description = description
                category.save()
                messages.success(request, "Category updated successfully.")
            else:
                messages.error(request, "Category with this name already exists.")
        else:
            messages.error(request, "Name and description are required.")
    return render(request, "category.html", {
        "name": name,
        "description": description,
        "category": category,
        "messages": messages.get_messages(request)
    } )

# Delete Category
def delete_category(request, id):
    category = Category.objects.get(id=id)
    if request.method == "POST":
        category.delete()
        messages.success(request, "Category deleted successfully.")
    return redirect("dashboard")



def search_events(request):
    query = request.GET.get('q')
    if query:
        events = Event.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query) | Q(location__icontains=query)
        ).distinct()
    else:
        events = Event.objects.none()
    return render(request, 'dashboard.html', {'events': events, 'query': query})
