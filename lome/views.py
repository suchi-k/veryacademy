from django.shortcuts import render
from django.http import HttpResponse
from lome.models import Brand
from django.views.decorators.csrf import csrf_exempt
from utils.common import get_nickname

# Create your views here.

def home(request):
    print(request, type(request))
    return HttpResponse('Hello Home..!')

def get_students(request):
    print(request)
    return HttpResponse('getting students..!')

@csrf_exempt
def new(request):
    """ Create a new object for Brand """
    if request.method == "POST":
        name = request.POST.get("name", "")
        nickname = request.POST.get('nickname', "")

        try:
            # Brand.objects.create(name=name, nickname=nickname)

            b = Brand(name=name)
            b.nickname = nickname if nickname else get_nickname()
            b.save()

            return HttpResponse('Brand Object Created successfully..!')
        except Exception:
            return HttpResponse("Unique rule violated, Object cannot be created")
    else:
        return HttpResponse("Method Not Allowed")
