from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings

def index(request):

    count = settings.REDIS_CLIENT.incr("page_views")
    return HttpResponse(f"tihs page {count} views.")

