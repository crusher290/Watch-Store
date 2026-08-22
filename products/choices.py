from django.db import models
from django.utils.translation import gettext_lazy as _

class Gender(models.TextChoices):
    MEN = 'men', _('Men')
    WOMEN = 'women', _('women')
    
class Origin(models.TextChoices):
    SWISS = "SWISS", _("Swiss")
    JAPAN = "JAPAN", _("Japan")
    GERMANY = "GERMANY", _("Germany")
    USA = "USA", _("USA")
    CHINA = "CHINA", _("China")

class StrapMaterial(models.TextChoices):
    LEATHER = "LEATHER", _("Leather")
    METAL = "METAL", _("Metal")
    SILICONE = "SILICONE", _("Silicone")
    RUBBER = "RUBBER", _("Rubber")
    NYLON = "NYLON", _("Nylon")

class Usage(models.TextChoices):
    CASUAL = "CASUAL", _("Casual")
    FORMAL = "FORMAL", _("Formal")
    SPORT = "SPORT", _("Sport")
    SMART = "SMART", _("Smart")
    MILITARY = "MILITARY", _("Military")

class Design(models.TextChoices):
    ANALOG = "ANALOG", _("Analog")
    DIGITAL = "DIGITAL", _("Digital")
    ANALOG_DIGITAL = "ANALOG_DIGITAL", _("Analog & Digital")

class Engine(models.TextChoices):
    QUARTZ = "QUARTZ", _("Quartz")
    AUTOMATIC = "AUTOMATIC", _("Automatic")
    MECHANICAL = "MECHANICAL", _("Mechanical")
    SOLAR = "SOLAR", _("Solar")