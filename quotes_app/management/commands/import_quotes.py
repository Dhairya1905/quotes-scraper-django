"""
Management command to import quotes from CSV file into Django database.
"""

import csv
import os
from django.core.management.base import BaseCommand
from quotes_app.models import Quote


class Command(BaseCommand):
    help = 'Import quotes from CSV file into the database'

    def add_arguments(self, parser):
        parser.add_argument(
            'csv_file',
            type=str,
            help='Path to the CSV file to import',
            nargs='?',
            default='quotes.csv'
        )

    def handle(self, *args, **options):
        csv_file = options['csv_file']
        
        # Check if file exists
        if not os.path.exists(csv_file):
            self.stdout.write(
                self.style.ERROR(f'CSV file "{csv_file}" not found.')
            )
            return
        
        # Read and import CSV data
        imported_count = 0
        skipped_count = 0
        
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                try:
                    # Create or get quote (using unique constraint on quote text)
                    quote, created = Quote.objects.get_or_create(
                        quote=row['quote'],
                        defaults={
                            'author': row['author'],
                            'tags': row['tags'],
                            'author_profile': row['author_profile'] if row['author_profile'] else None
                        }
                    )
                    
                    if created:
                        imported_count += 1
                    else:
                        skipped_count += 1
                        
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'Error importing quote: {e}')
                    )
                    skipped_count += 1
                    continue
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully imported {imported_count} quotes. '
                f'Skipped {skipped_count} duplicates/existing entries.'
            )
        )
