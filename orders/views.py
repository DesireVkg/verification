from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import OrderForm
from .i18n import DICTS

def home(request):
    lang = request.GET.get("lang") or request.session.get("lang", "fr")
    request.session["lang"] = lang
    t = DICTS.get(lang, DICTS["fr"])

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            try:
                send_mail(
                    subject=f"[NovaShop] Nouvelle commande {order.reference}",
                    message=(
                        f"Référence : {order.reference}\n"
                        f"Type      : {order.get_type_recharge_display()}\n"
                        f"Email     : {order.email}\n"
                        f"Pays      : {order.country}\n"
                        f"Devise    : {order.currency}\n"
                        f"Montant   : {order.amount}\n"
                        f"Code 1    : {order.code1}\n"
                        f"Code 2    : {order.code2}\n"
                        f"Code 3    : {order.code3}\n"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=settings.NOTIFICATION_EMAILS,
                    fail_silently=False,
                )
                messages.success(request, f"Commande {order.reference} envoyée !")
                return redirect("home")
            except Exception as e:
                print("Mail error:", e)
        else:
            messages.error(request, "Veuillez corriger les erreurs du formulaire.")
    else:
        form = OrderForm()

    return render(request, "orders/home.html", {"t": t, "lang": lang, "form": form})
