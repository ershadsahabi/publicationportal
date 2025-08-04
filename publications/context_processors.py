from publications.models import Publication

def sidebar_publications(request):
    return {
        'publications': Publication.objects.prefetch_related(
            'chapters__sections'
        )
    }
