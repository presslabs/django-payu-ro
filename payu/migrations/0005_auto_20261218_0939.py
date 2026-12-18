from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('payu', '0004_auto_20210628_1208'),
    ]

    operations = [
        migrations.AlterField(
            model_name='payuipn',
            name='ORDERNO',
            field=models.CharField(max_length=16, verbose_name='Merchant order #'),
        ),
        migrations.AlterField(
            model_name='payuipn',
            name='REFNO',
            field=models.CharField(max_length=16, verbose_name='ePayment reference'),
        ),
    ]
