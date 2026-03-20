from django.shortcuts import render, redirect, get_object_or_404
from .models import Note


from django.db.models import Q

def note_list(request):
    query = request.GET.get('q')

    if query and query.strip():
        notes = Note.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).only('id', 'title', 'content').order_by('-created_at')[:20]
    else:
        notes = Note.objects.all().only('id', 'title', 'content').order_by('-created_at')[:20]

    return render(request, 'notes/note_list.html', {
        'notes': notes,
        'query': query
    })


# CREATE
def note_create(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')  # 👈 NEW

        Note.objects.create(
            title=title,
            content=content,
            image=image
        )
        return redirect('note_list')

    return render(request, 'notes/note_form.html')


# UPDATE
def note_update(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == "POST":
        note.title = request.POST.get('title')
        note.content = request.POST.get('content')

        if request.FILES.get('image'):
            note.image = request.FILES.get('image')  # 👈 UPDATE IMAGE

        note.save()
        return redirect('note_list')

    return render(request, 'notes/note_form.html', {'note': note})

# DELETE
def note_delete(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == "POST":
        note.delete()
        return redirect('note_list')

    return render(request, 'notes/note_confirm_delete.html', {'note': note})

from django.http import JsonResponse
from django.db.models import Q
from .models import Note

def note_search(request):
    query = request.GET.get('q')

    if query:
        notes = Note.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).values('id', 'title', 'content', 'image')  # 👈 IMPORTANT
    else:
        notes = []

    return JsonResponse(list(notes), safe=False)