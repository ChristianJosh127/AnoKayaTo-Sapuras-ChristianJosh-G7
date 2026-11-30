
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import DreamEntry, DreamSymbol
from .forms import DreamEntryForm


@login_required
def dream_list(request):
    dreams = DreamEntry.objects.filter(
        user=request.user
    ).prefetch_related(
        'symbols__interpretations__sources'
    )

    return render(request, 'dreams/dream_list.html', {
        'dreams': dreams
    })


@login_required
def dream_create(request):
    if request.method == 'POST':
        form = DreamEntryForm(request.POST)

        if form.is_valid():
            dream = form.save(commit=False)
            dream.user = request.user
            dream.save()
            form.save_m2m()

            messages.success(request, 'Dream entry saved successfully.')
            return redirect('dream_list')
    else:
        form = DreamEntryForm()

    return render(request, 'dreams/dream_form.html', {
        'form': form,
        'page_title': 'Record a Dream'
    })


@login_required
def dream_update(request, pk):
    dream = get_object_or_404(
        DreamEntry,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = DreamEntryForm(request.POST, instance=dream)

        if form.is_valid():
            form.save()
            messages.success(request, 'Dream entry updated successfully.')
            return redirect('dream_list')
    else:
        form = DreamEntryForm(instance=dream)

    return render(request, 'dreams/dream_form.html', {
        'form': form,
        'page_title': 'Edit Dream'
    })


@login_required
def dream_delete(request, pk):
    dream = get_object_or_404(
        DreamEntry,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        dream.delete()
        messages.success(request, 'Dream entry deleted successfully.')
        return redirect('dream_list')

    return render(request, 'dreams/dream_confirm_delete.html', {
        'dream': dream
    })


def symbol_lookup(request):
    query = request.GET.get('q', '').strip()

    symbols = DreamSymbol.objects.prefetch_related(
        'interpretations__sources'
    ).order_by('name')

    if query:
        symbols = symbols.filter(name__icontains=query)

    return render(request, 'dreams/symbol_lookup.html', {
        'symbols': symbols,
        'query': query
    })


@login_required
def pattern_tracker(request):
    dream_count = DreamEntry.objects.filter(
        user=request.user
    ).count()

    required_dreams = 15
    eligible = dream_count >= required_dreams
    remaining_dreams = max(required_dreams - dream_count, 0)

    recurring_symbols = []

    if eligible:
        recurring_symbols = DreamSymbol.objects.filter(
            dream_entries__user=request.user
        ).annotate(
            dream_count=Count('dream_entries', distinct=True)
        ).filter(
            dream_count__gte=2
        ).order_by('-dream_count', 'name')

    return render(request, 'dreams/pattern_tracker.html', {
        'dream_count': dream_count,
        'required_dreams': required_dreams,
        'remaining_dreams': remaining_dreams,
        'eligible': eligible,
        'recurring_symbols': recurring_symbols,
    })
