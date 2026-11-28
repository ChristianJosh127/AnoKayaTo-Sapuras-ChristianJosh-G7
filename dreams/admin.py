
from django.contrib import admin
from .models import (
    DreamEntry,
    DreamSymbol,
    DreamEntrySymbol,
    DreamInterpretation,
    InterpretationSource
)


@admin.register(DreamSymbol)
class DreamSymbolAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'created_at')
    search_fields = ('name', 'category')
    list_filter = ('category',)


@admin.register(DreamEntry)
class DreamEntryAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'dream_date', 'created_at')
    search_fields = ('title', 'dream_text', 'user__username')
    list_filter = ('dream_date',)


@admin.register(DreamInterpretation)
class DreamInterpretationAdmin(admin.ModelAdmin):
    list_display = ('title', 'symbol', 'created_at', 'updated_at')
    search_fields = ('title', 'meaning', 'symbol__name')
    list_filter = ('symbol',)
    filter_horizontal = ('sources',)


@admin.register(InterpretationSource)
class InterpretationSourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'organization', 'publication_date')
    search_fields = ('title', 'author', 'organization')


admin.site.register(DreamEntrySymbol)
