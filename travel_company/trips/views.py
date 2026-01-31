from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404
from .models import TravelProject, ProjectPlace
from .services import validate_place
import json

@csrf_exempt
def project_list(request):
    projects = TravelProject.objects.all()
    data = [
        {
            "id": p.id,
            "name": p.name,
            "completed": p.completed
        }
        for p in projects
    ]
    return JsonResponse(data, safe=False)

@csrf_exempt
def project_create(request):
    if request.method != "POST":
        return HttpResponseBadRequest("POST only")

    body = json.loads(request.body)

    project = TravelProject.objects.create(
        name=body["name"],
        description=body.get("description"),
        start_date=body.get("start_date")
    )

    for place in body.get("places", []):
        place_data = validate_place(place["external_id"])
        if not place_data:
            return HttpResponseBadRequest("Invalid place ID")

        ProjectPlace.objects.create(
            project=project,
            external_id=place_data["external_id"],
            title=place_data["title"]
        )

    return JsonResponse({"id": project.id, "name": project.name})

@csrf_exempt
def project_delete(request, project_id):
    project = get_object_or_404(TravelProject, id=project_id)

    if project.places.filter(visited=True).exists():
        return HttpResponseBadRequest(
            "Cannot delete project with visited places"
        )

    project.delete()
    return JsonResponse({"status": "deleted"})


@csrf_exempt
def place_list(request, project_id):
    project = get_object_or_404(TravelProject, id=project_id)

    places = project.places.all()
    data = [
        {
            "id": p.id,
            "title": p.title,
            "visited": p.visited,
            "notes": p.notes
        }
        for p in places
    ]
    return JsonResponse(data, safe=False)

@csrf_exempt
def place_add(request, project_id):
    if request.method != "POST":
        return HttpResponseBadRequest("POST only")

    project = get_object_or_404(TravelProject, id=project_id)
    body = json.loads(request.body)

    place_data = validate_place(body["external_id"])
    if not place_data:
        return HttpResponseBadRequest("Invalid place")

    place = ProjectPlace.objects.create(
        project=project,
        external_id=place_data["external_id"],
        title=place_data["title"]
    )

    return JsonResponse({"id": place.id, "title": place.title})

@csrf_exempt
def place_update(request, project_id, place_id):
    place = get_object_or_404(
        ProjectPlace,
        id=place_id,
        project_id=project_id
    )

    body = json.loads(request.body)

    place.notes = body.get("notes", place.notes)
    place.visited = body.get("visited", place.visited)
    place.save()

    return JsonResponse({"status": "updated"})
