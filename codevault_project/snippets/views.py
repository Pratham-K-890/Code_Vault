from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Snippet
from .forms import SnippetForm
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import PermissionDenied
from django.contrib.auth import logout
from django.core.paginator import Paginator
from django.db.models import Q




from django.contrib.auth.forms import UserCreationForm

class StyledUserCreationForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

def register(request):
    if request.method == 'POST':
        form = StyledUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')
    else:
        form = StyledUserCreationForm()
    return render(request, 'register.html', {'form': form})


@login_required
def home(request):
    return render(request, 'home.html')

def logout_view(request):
    logout(request)
    return redirect('login')


def snippet_list(request):
    query = request.GET.get('q')
    snippets = Snippet.objects.all().order_by('-created_at')  # newest first
    if query:
        snippets = snippets.filter(
            Q(title__icontains=query) | Q(code__icontains=query)
        )

      # Pagination
    paginator = Paginator(snippets, 10)  # 10 snippets per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'snippets/snippet_list.html', {'page_obj': page_obj})

def snippet_detail(request, pk):
    snippet = get_object_or_404(Snippet, pk=pk)
    return render(request, 'snippets/snippet_detail.html', {'snippet': snippet})

@login_required
def snippet_create(request):
    if request.method == 'POST':
        form = SnippetForm(request.POST, request.FILES)
        if form.is_valid():
            snippet = form.save(commit=False)
            snippet.owner = request.user
            snippet.save()
            form.save_m2m()
            messages.success(request, "Snippet created successfully!")
            return redirect('snippet_detail', pk=snippet.pk)
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = SnippetForm()
    return render(request, 'snippets/snippet_form.html', {'form': form})


@login_required
def snippet_edit(request, pk):
    snippet = get_object_or_404(Snippet, pk=pk)

    # Only the snippet owner or superuser can edit
    if snippet.owner != request.user and not request.user.is_superuser:
        raise PermissionDenied  # returns 403 Forbidden

    if request.method == 'POST':
        # include request.FILES for file uploads
        form = SnippetForm(request.POST, request.FILES, instance=snippet)
        if form.is_valid():
            form.save()
            messages.success(request, "Snippet updated successfully!")
            return redirect('snippet_detail', pk=snippet.pk)
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = SnippetForm(instance=snippet)

    return render(request, 'snippets/snippet_form.html', {'form': form})






@login_required
def snippet_delete(request, pk):
    snippet = get_object_or_404(Snippet, pk=pk)
    
    # Permission check: superuser OR owner
    if not (request.user.is_superuser or snippet.owner == request.user):
        raise PermissionDenied  # -> 403 Forbidden

    if request.method == "POST":
        snippet.delete()
        messages.success(request, "Snippet deleted successfully!")
        return redirect('snippet_list')

    return render(request, 'snippets/snippet_confirm_delete.html', {'snippet': snippet})


