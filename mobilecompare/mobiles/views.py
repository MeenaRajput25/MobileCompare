
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.shortcuts import render

from .services import search_mobile


def home(request):
    return render(request, 'index.html')


@require_GET
def test_search(request):

    query = request.GET.get("q", "").strip()

    if len(query) < 3:
        return JsonResponse({
            "error": "Please enter at least 3 characters"
        }, status=400)

    try:

        results = search_mobile(query)

        print("SERPAPI RESULTS:", results)

        if isinstance(results, dict) and "error" in results:
            return JsonResponse(results, status=502)

        if not isinstance(results, list):
            return JsonResponse({
                "error": "Invalid product data returned"
            }, status=502)

        return JsonResponse({
            "query": query,
            "total_results": len(results),
            "results": results
        })

    except Exception as e:

        import traceback

        traceback.print_exc()

        return JsonResponse({
            "error": str(e)
        }, status=500)

