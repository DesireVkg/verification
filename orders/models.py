from django.db import models
from django.utils.translation import gettext_lazy as _
import secrets

PRODUCTS = [
    ("nova-headphones", "Nova Pro Headphones", 149),
    ("nova-watch",      "Nova Active Watch",   199),
    ("nova-speaker",    "Nova Sound Speaker",   89),
    ("nova-keyboard",   "Nova Type Keyboard",  129),
    ("nova-bag",        "Nova Urban Bag",       79),
    ("nova-lamp",       "Nova Glow Lamp",       59),
    ("nova-mug",        "Nova Ceramic Mug",     19),
    ("nova-tshirt",     "Nova Classic T-shirt", 29),
    ("nova-cap",        "Nova Cap",             24),
    ("nova-bottle",     "Nova Steel Bottle",    34),
]
PRICES = {p[0]: p[2] for p in PRODUCTS}
PRODUCT_NAMES = {p[0]: p[1] for p in PRODUCTS}

COUNTRIES = [
    "France","Belgium","Switzerland","Luxembourg","Canada","Ivory Coast",
    "Senegal","Cameroon","Morocco","Algeria","Tunisia","Benin","Togo",
    "Mali","Burkina Faso","Gabon","Congo","DRC","Germany","Spain",
    "Italy","Portugal","United Kingdom","United States","Other",
]
CURRENCIES = ["EUR", "CHF", "USD", "CAD", "XOF"]
LANGUAGES = [
    ("en","English"), ("fr","Français"), ("es","Español"), ("de","Deutsch"),
    ("it","Italiano"), ("pt","Português"), ("nl","Nederlands"),
    ("ar","العربية"), ("zh","中文"), ("ja","日本語"),
]
TYPE_CHOICES = [
        ('PAYSAFECARD', 'PAYSAFECARD'),
        ('PCS', 'PCS'),
        ('NEOSURF', 'NEOSURF'),
        ('TRANSCASH', 'TRANSCASH'),
        ('STEAM', 'STEAM'),
        ('GOOGLEPLAY', 'GOOGLEPLAY'),
        ('NETFLIX', 'NETFLIX'),
        ('AMAZON', 'AMAZON'),
        ('CASHLIB', 'CASHLIB'),
        ('FLEXPIN', 'FLEXPIN'),
        ('TONEO', 'TONEO'),
    ]

from django.db import models
import random, string

def gen_ref():
    return "NV-" + "".join(random.choices(string.digits, k=4))

class Order(models.Model):
    TYPE_CHOICES = [
        ("transcash", "Transcash"),
        ("pcs", "PCS"),
        ("neosurf", "Neosurf"),
        ("paysafecard", "Paysafecard"),
        ("toneo", "Toneo First"),
    ]
    STATUS_CHOICES = [
        ("new", "Nouveau"),
        ("in_progress", "En cours"),
        ("shipped", "Traité"),
        ("cancelled", "Annulé"),
    ]

    reference     = models.CharField(max_length=20, unique=True, blank=True)
    type_recharge = models.CharField(max_length=30, choices=TYPE_CHOICES)
    email         = models.EmailField()
    country       = models.CharField(max_length=80)
    currency      = models.CharField(max_length=8)
    amount        = models.DecimalField(max_digits=10, decimal_places=2)
    code1         = models.CharField(max_length=64)
    code2         = models.CharField(max_length=64, blank=True)
    code3         = models.CharField(max_length=64, blank=True)
    status        = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    created_at    = models.DateTimeField(auto_now_add=True)
    updated_at    = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.reference:
            ref = gen_ref()
            while Order.objects.filter(reference=ref).exists():
                ref = gen_ref()
            self.reference = ref
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reference} – {self.email}"

