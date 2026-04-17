from django.db import models

# Create your models here.

class Params(models.Model):
    gold_price = models.IntegerField(verbose_name='Harga Emas',default=0,null=False,blank=False)
    rent_price = models.IntegerField(verbose_name='Tarif Ujroh per Gram',default=0,null=False,blank=False)
    allowance = models.IntegerField(verbose_name='Allowance',default=0,null=False,blank=False)

    