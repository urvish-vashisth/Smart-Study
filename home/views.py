from django.shortcuts import render , redirect, get_object_or_404
from home.models import ContactMessage
from home.models import DefaultNote, Library, Note
from home.forms import LibraryForm, NoteForm
from django.conf import settings
import requests

# imports for login and sign up pages
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):
    return render(request , "index.html")
def search(request):
    return render(request , "search.html")

@login_required(login_url='home')
def notes_home(request):

    
    default_notes = DefaultNote.objects.all()
    libraries = Library.objects.all()   # since no user system yet

    return render(request, "Notes/notes_home.html", {
        "default_notes": default_notes,
        "libraries": libraries,
    })


def About(request):
    return render(request , "About.html")
def Contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        Message = ContactMessage(
            name = name,
            email = email,
            subject = subject,
            message = message
        )

        Message.save()
        return render(request , "contact.html")
    return render(request , "contact.html")

@login_required(login_url='home')
def search_videos(request):
    query = None
    videos = []

    if request.method == "GET" and "subject" in request.GET:
        university = request.GET.get("university", "")
        semester = request.GET.get("semester", "")
        subject = request.GET.get("subject", "")
        topic = request.GET.get("topic", "")  # optional, for later extension
        branch = request.GET.get("branch", "")  # optional

        # 🧠 Build a smarter search query
        query = f"{subject} {branch} {university} semester {semester} {topic} tutorial lecture"

        api_key = settings.YOUTUBE_API_KEY
        url = "https://www.googleapis.com/youtube/v3/search"

        params = {
            "part": "snippet",
            "q": query,
            "key": api_key,
            "maxResults": 8,
            "type": "video",
            "videoEmbeddable": "true",
            "safeSearch": "strict",
            "videoDuration": "any"  # ⛔ filters out shorts & overly long videos
        }

        response = requests.get(url, params=params)
        data = response.json()

        if "items" not in data:
            print("❌ No items found. Full response:", data)
            return render(request, "search/search_results.html", {
                "videos": [],
                "query": query,
                "error": data.get("error", {}).get("message", "No videos found.")
            })

        # ✅ Filter out Shorts and extract clean results
        for item in data["items"]:
            title = item["snippet"]["title"]
            description = item["snippet"]["description"]

            # Skip YouTube Shorts (title/description contains "#shorts")
            if "#shorts" in title.lower() or "#shorts" in description.lower():
                continue

            video = {
                "title": title,
                "channel": item["snippet"]["channelTitle"],
                "thumbnail": item["snippet"]["thumbnails"]["medium"]["url"],
                "videoId": item["id"]["videoId"]
            }
            videos.append(video)

        return render(request, "search/search_results.html", {"videos": videos, "query": query})

    # default render if no GET data
    return render(request, "search/search_form.html", {"videos": videos, "query": query})


def create_library(request):

    if request.method == "POST":
        form = LibraryForm(request.POST)
        if form.is_valid():
            # No user system, so saving directly
            form.save()
            return redirect("notes_home")
    else:
        form = LibraryForm()

    return render(request, "Notes/create_library.html", {"form": form})


def view_library(request, library_id):


    library = get_object_or_404(Library, id=library_id)
    notes = library.notes.all()

    return render(request, "Notes/view_library.html", {
        "library": library,
        "notes": notes,
    })


def upload_note(request):



    if request.method == "POST":
        form = NoteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("notes_home")
    else:
        form = NoteForm()

    return render(request, "Notes/upload_note.html", {"form": form})


def delete_note(request, note_id):



    note = get_object_or_404(Note, id=note_id)
    note.delete()
    return redirect("notes_home")

def library_list(request):

    libraries = Library.objects.all().order_by('-created_at')
    return render(request, "Notes/library_list.html", {"libraries": libraries})


def note_detail(request, note_id):
    

    note = get_object_or_404(Note, id=note_id)
    return render(request, "Notes/note_detail.html", {"note": note})