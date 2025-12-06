from django.shortcuts import render, redirect, get_object_or_404
from .models import Locataires
from .form import LocataireForm

# Create your views
def liste_locataire(request):
    locataire = Locataires.objects.all()
    return render (request,'locataires/liste.html',{'locataire': locataire})

def ajouter_locataire(request):
    form = LocataireForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('liste_locataires')
    return render(request, 'locataires/formulaire.html', {'form': form})

def modifier_locataire(request, id):
    Locataire = get_object_or_404(Locataires, id=id)
    form = LocataireForm(request.POST or None, instance=Locataire)
    if form.is_valid():
        form.save()
        return redirect('liste_locataires')
    return render(request, 'locataires/formulaire.html', {'form': form})

def supprimer_locataire(request, id):
    Locataire = get_object_or_404(Locataires, id=id)
    if request.method == 'POST':
        Locataire.delete()
        return redirect('liste_locataires')
    return render(request, 'locataires/confirmer_suppression.html', {'locataire': Locataire})

    