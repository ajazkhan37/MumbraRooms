from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('listings', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='listing',
            name='deposit',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=12),
        ),
        migrations.AddField(
            model_name='listing',
            name='location_google_maps_link',
            field=models.URLField(default='', blank=True, max_length=500),
        ),
        migrations.AddField(
            model_name='listing',
            name='property_type',
            field=models.CharField(
                choices=[
                    ('apartment', 'Apartment'),
                    ('studio', 'Studio'),
                    ('house', 'House'),
                    ('commercial', 'Commercial'),
                ],
                default='apartment',
                max_length=40,
            ),
        ),
    ]

