from django.db import migrations


def rename_users_to_accounts_user(apps, schema_editor):
    # Only targets SQLite; safe no-op otherwise.
    if schema_editor.connection.vendor != 'sqlite':
        return

    connection = schema_editor.connection
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT name FROM sqlite_master
        WHERE type='table' AND name IN ('users', 'accounts_user')
        """
    )
    existing = {row[0] for row in cursor.fetchall()}

    if 'users' in existing and 'accounts_user' not in existing:
        cursor.execute('ALTER TABLE users RENAME TO accounts_user')


class Migration(migrations.Migration):
    dependencies = [
        ('accounts', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(rename_users_to_accounts_user, reverse_code=migrations.RunPython.noop),
    ]
