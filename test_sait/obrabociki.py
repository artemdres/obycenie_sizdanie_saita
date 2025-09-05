from django.http import HttpResponse
from django.shortcuts import render, redirect
from test_sait import models
from test_sait import forms
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
@login_required
def artem(zapros):
    otvet=render(zapros, "Artem.html")
    
    return otvet
@login_required
def secret(zapros, secret_id_1):
    otvet=render(zapros, "secret.html", {"secret_1":secret_id_1} )
    return otvet



@login_required
def glavna(zapros):
    
    otvet=render(zapros, "home.html")
    
    return otvet



@login_required
def book(zapros, book_id):
    try:
        book=models.Book.objects.get(id=book_id)
        otvet=render(zapros,"book.html", {"kniga":book})
        return otvet
    except models.Book.DoesNotExist:
        otvet=render(zapros, "osibka.html")
        return otvet

@login_required
def books(zapros):
    print(zapros.GET)
    if len(zapros.GET)!=0:
        min_poisk=zapros.GET["min_cen"]
        max_poisk=zapros.GET["max_cen"]
        if len(min_poisk)==0:
            min_poisk=str(0)
        if len(max_poisk)==0:
            max_poisk=str(1000000000000000000000000000) 
        if min_poisk.isdigit()==False:
            min_poisk=str(0)
        if max_poisk.isdigit()==False:
            max_poisk=str(1000000000000000000000000000)
            
            
                
        books=models.Book.objects.filter(stoimost__range=[int(min_poisk), int(max_poisk)])
        
        otvet=render(zapros, "books.html", {"knigi":books})
        return otvet
    else:
        books=models.Book.objects.all()
        
        otvet=render(zapros, "books.html", {"knigi":books})
        return otvet

@login_required
def rabotniki(zapros):
    if len(zapros.GET) !=0: 
        poisk=zapros.GET["poisk"]
        print(poisk)
        rabotniki=models.Rabotniki.objects.filter(vozrast__gt=int(poisk))
        otvet=render(zapros, "rabotniki.html", {"rabotniks":rabotniki})
        return otvet
    else:
        rabotniki=models.Rabotniki.objects.all()
        otvet=render(zapros, "rabotniki.html", {"rabotniks":rabotniki})
        return otvet   

@login_required
def events(zapros):
    if len(zapros.GET) !=0: 
        poisk=zapros.GET["poisk"]
        print(poisk)
        events=models.Event.objects.filter(vozrast__gt=int(poisk))
        otvet=render(zapros, "events.html", {"events":events})
        return otvet
    else:
        events=models.Event.objects.all()
        otvet=render(zapros, "events.html", {"events":events})
        return otvet   



@login_required
def rabotnik(zapros, rabotnik_id):
    try:
        rabotnik=models.Rabotniki.objects.get(id=rabotnik_id)
        otvet=render(zapros,"rabotnik.html", {"rab":rabotnik, "arbyz":"привет"})
        return otvet
    except models.Rabotniki.DoesNotExist:
        otvet=render(zapros, "osibka.html")
        return otvet
    
    
    
    
@login_required
def dobavit_knigy(zapros):
    if len(zapros.GET)==4:
        nazvanie=zapros.GET["Nazvanie"]
        avtor=zapros.GET["Avtor"]
        strnic=zapros.GET["Strnic"]
        cena=zapros.GET["Cena"]
        models.Book.objects.create(nazvanie_book=nazvanie, avtor=avtor, stranic=strnic, stoimost=cena)
        otvet=render(zapros, "dobavlenie_knigi.html")
        return otvet
    else:
        otvet=render(zapros, "dobavlenie_knigi.html")
        return otvet
@login_required    
def dobavit_rabotnika(zapros):
    if len(zapros.GET)==4:
        ima=zapros.GET["Ima"]
        vozrast=zapros.GET["Vozrast"]
        dolznost=zapros.GET["Dolznost"]
        zarplata=zapros.GET["Zarplata"]
        models.Rabotniki.objects.create(ima=ima, vozrast=vozrast, dolznost=dolznost, zarplata=zarplata)
        otvet=render(zapros, "dobavit_rabotnika.html")
        return otvet
    else:
        otvet=render(zapros, "dobavit_rabotnika.html")
        return otvet
    
    
    
    
@login_required    
def dobavit_rabotnika2(zapros):
    if zapros.method=="GET":
        
        dobavit_rabotnika_inpyti=forms.Dobavlenir_rabotnika_form()
        
        
        
        
        otvet=render(zapros, "dobavit_rabotnika2.html", {"inpyti":dobavit_rabotnika_inpyti})
        return otvet
    elif zapros.method=="POST":
        dobavit_rabotnika_inpyti=forms.Dobavlenir_rabotnika_form(zapros.POST)
        if dobavit_rabotnika_inpyti.is_valid()==True:
            dobavit_rabotnika_inpyti.save()
            dobavit_rabotnika_inpyti=forms.Dobavlenir_rabotnika_form()
            otvet=render(zapros, "dobavit_rabotnika2.html",  {"inpyti":dobavit_rabotnika_inpyti})
            return otvet
        else:
            otvet=render(zapros, "dobavit_rabotnika2.html",  {"inpyti":dobavit_rabotnika_inpyti})
            return otvet
        
        
        
        
@login_required        
def dobavlenie_knigi2(zapros):
    if zapros.method=="GET":
        
        dobavit_knigy_inpyti=forms.Dobavlenir_knigi_form()
        
        
        
        
        otvet=render(zapros, "dobavlenie_knigi2.html", {"inpyti":dobavit_knigy_inpyti})
        return otvet
    elif zapros.method=="POST":
        dobavit_knigy_inpyti=forms.Dobavlenir_knigi_form(zapros.POST)
        if dobavit_knigy_inpyti.is_valid()==True:
            dobavit_knigy_inpyti.save()
            dobavit_knigy_inpyti=forms.Dobavlenir_knigi_form()
            otvet=render(zapros, "dobavlenie_knigi2.html",  {"inpyti":dobavit_knigy_inpyti})
            return otvet
        else:
            otvet=render(zapros, "dobavlenie_knigi2.html",  {"inpyti":dobavit_knigy_inpyti})
            return otvet
    
    
@login_required    
def dobavlenie_event(zapros):
    if zapros.method=="GET":
                
        dobavlenie_event_inpyti=forms.Dobavlenie_event_from ()
                
                
                
                
        otvet=render(zapros, "dobavlenie_event.html", {"inpyti":dobavlenie_event_inpyti})
        return otvet
    elif zapros.method=="POST":
        dobavlenie_event_inpyti=forms.Dobavlenie_event_from(zapros.POST)
        if dobavlenie_event_inpyti.is_valid()==True:
            dobavlenie_event_inpyti.save()
            dobavlenie_event_inpyti=forms.Dobavlenie_event_from()
            otvet=render(zapros, "dobavlenie_event.html",  {"inpyti":dobavlenie_event_inpyti})
            return otvet
        else:
            otvet=render(zapros, "dobavlenie_event.html",  {"inpyti":dobavlenie_event_inpyti})
            return otvet
        
        
        
        
        
@login_required        
def event(zapros, event_id):
    try:
        event=models.Event.objects.get(id=event_id)
        otvet=render(zapros,"event.html", {"event":event})
        return otvet
    except models.Event.DoesNotExist:
        otvet=render(zapros, "osibka.html")
        return otvet
    
    
@login_required    
def accounts_login(zapros):
    if zapros.method=="GET":
        otvet=render(zapros, "accounts_login.html")
        return otvet
    if zapros.method=="POST":
        log=zapros.POST["login"]
        pas=zapros.POST["pass"]
        polzovatel=authenticate(zapros, username=log, password=pas)
        if polzovatel==None:
            otvet=render(zapros, "accounts_login.html")
            return otvet
        else:
            login(zapros, polzovatel)
            otvet=redirect("glavna")
            return otvet
        
        
@login_required        
def accounts_logout(zapros):
    logout(zapros)
    otvet=redirect("glavna")
    return otvet