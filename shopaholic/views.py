from django.shortcuts import render

# Create your views here.
def post_list(request):
    return render(request, 'shopaholic/post_list.html', {})