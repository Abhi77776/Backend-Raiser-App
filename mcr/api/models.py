#api/models.py

from django.db import models
from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.core.validators import RegexValidator

class Corporation(models.Model):
    corp_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    area = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    def __str__(self):
        return self.corp_id


class ComplaintRaiser(models.Model):
    raiser_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    area = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    def __str__(self):
        return self.raiser_id


class Complaint(models.Model):
    complaint_id = models.CharField(max_length=100, unique=True, blank=True)
    description = models.TextField()
    area = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    pin_code = models.CharField(
        max_length=6,
        validators=[RegexValidator(regex=r'^\d{6}$', message="PIN code must be a 6-digit number.")]
    )
    corp_id = models.ForeignKey(Corporation, to_field='corp_id', on_delete=models.CASCADE)
    raiser_id = models.ForeignKey(ComplaintRaiser, to_field='raiser_id', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='complaints/', blank=True, null=True)

    def __str__(self):
        return f"{self.complaint_id} - {self.area}, {self.district} ({self.pin_code})"


# Auto-generate complaint_id
@receiver(pre_save, sender=Complaint)
def generate_complaint_id(sender, instance, **kwargs):
    if not instance.complaint_id:
        last = Complaint.objects.exclude(complaint_id="").order_by('id').last()
        if last and last.complaint_id.startswith('CMP'):
            try:
                last_id = int(last.complaint_id.replace('CMP', ''))
                new_id = f"CMP{last_id + 1:03d}"
            except ValueError:
                new_id = "CMP001"
        else:
            new_id = "CMP001"
        instance.complaint_id = new_id


# Auto-generate corp_id
@receiver(pre_save, sender=Corporation)
def generate_corp_id(sender, instance, **kwargs):
    if not instance.corp_id:
        last = Corporation.objects.exclude(corp_id="").order_by('id').last()
        if last and last.corp_id.startswith('CORP'):
            try:
                last_id = int(last.corp_id.replace('CORP', ''))
                new_id = f"CORP{last_id + 1:03d}"
            except ValueError:
                new_id = "CORP001"
        else:
            new_id = "CORP001"
        instance.corp_id = new_id


# Auto-generate raiser_id
@receiver(pre_save, sender=ComplaintRaiser)
def generate_raiser_id(sender, instance, **kwargs):
    if not instance.raiser_id:
        last = ComplaintRaiser.objects.exclude(raiser_id="").order_by('id').last()
        if last and last.raiser_id.startswith('RAISER'):
            try:
                last_id = int(last.raiser_id.replace('RAISER', ''))
                new_id = f"RAISER{last_id + 1:03d}"
            except ValueError:
                new_id = "RAISER001"
        else:
            new_id = "RAISER001"
        instance.raiser_id = new_id
