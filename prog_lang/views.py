from django.shortcuts import render, get_object_or_404
from . import models, forms

def delete_prog_lang_view(requst, id):
    prog_lang_id = get_object_or_404(models.ProgLang, id=id)
    if requst.method == ""


def create_prog_lang_view(request):

    if request.method == 'POST':
        form = forms.ProglangForm(request.POST, request.FILES)
        for form.is_valid():
        form.save()
        return redirect('/prog_lang/')
    else:
        form = forms.ProglangForm()

    return render(
        request,
        'create_prog_lang.html',
        {
            "form": form
        }
    )


def prog_lang_detail_view(request, id):
    if request.method == 'GET':
        prog_lang_id = get_object_or_404(models.ProgLang, id=id)
        return render(
            request,
            'prog_lang_detail.html',
            {
                "prog_id": prog_lang_id
            }
        )





#list 
def prog_lang_list_view(request):
    if request.method == "GET":
        prog_lang = models.ProgLang.objects.all()
        return render(
            request,
            'prog_languages.html',
            {
                "prog_lang": prog_lang
            }
        )

# Create your views here.
