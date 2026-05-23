from django.core.management.base import BaseCommand

from store.models import Book, Category


class Command(BaseCommand):
    help = 'Load sample categories and books for the bookstore.'

    def handle(self, *args, **options):
        categories = [
            {'name': 'Fiction', 'slug': 'fiction'},
            {'name': 'Science', 'slug': 'science'},
            {'name': 'Business', 'slug': 'business'},
            {'name': 'Self Improvement', 'slug': 'self-improvement'},
            {'name': 'Art & Design', 'slug': 'art-design'},
        ]

        books = [
            {
                'title': 'The Midnight Library',
                'author': 'Matt Haig',
                'cover_image': 'https://picsum.photos/seed/midnight-library/400/520',
                'category': 'fiction',
                'description': 'A story about second chances in a magical library between life and death.',
                'price': '18.99',
                'stock': 12,
                'slug': 'the-midnight-library',
            },
            {
                'title': 'The Night Circus',
                'author': 'Erin Morgenstern',
                'cover_image': 'https://picsum.photos/seed/night-circus/400/520',
                'category': 'fiction',
                'description': 'A lush tale of a magical competition and a circus that appears without warning.',
                'price': '17.50',
                'stock': 10,
                'slug': 'the-night-circus',
            },
            {
                'title': 'Where the Crawdads Sing',
                'author': 'Delia Owens',
                'cover_image': 'https://picsum.photos/seed/crawdads/400/520',
                'category': 'fiction',
                'description': 'A coming-of-age mystery set in the marshlands with a powerful emotional core.',
                'price': '16.25',
                'stock': 14,
                'slug': 'where-the-crawdads-sing',
            },
            {
                'title': 'Normal People',
                'author': 'Sally Rooney',
                'cover_image': 'https://picsum.photos/seed/normal-people/400/520',
                'category': 'fiction',
                'description': 'A modern romance about love, friendship, and the ties that bind two young people.',
                'price': '15.99',
                'stock': 18,
                'slug': 'normal-people',
            },
            {
                'title': 'The Great Gatsby',
                'author': 'F. Scott Fitzgerald',
                'cover_image': 'https://picsum.photos/seed/great-gatsby/400/520',
                'category': 'fiction',
                'description': 'An iconic novel about ambition, love, and the glittering emptiness of the Jazz Age.',
                'price': '13.99',
                'stock': 9,
                'slug': 'the-great-gatsby',
            },
            {
                'title': 'A Brief History of Time',
                'author': 'Stephen Hawking',
                'cover_image': 'https://picsum.photos/seed/history-time/400/520',
                'category': 'science',
                'description': 'The landmark volume in science writing by one of the great minds of our time.',
                'price': '22.50',
                'stock': 8,
                'slug': 'a-brief-history-of-time',
            },
            {
                'title': 'The Gene',
                'author': 'Siddhartha Mukherjee',
                'cover_image': 'https://picsum.photos/seed/the-gene/400/520',
                'category': 'science',
                'description': 'A gripping history of heredity and the science behind our genetic code.',
                'price': '21.00',
                'stock': 10,
                'slug': 'the-gene',
            },
            {
                'title': 'Cosmos',
                'author': 'Carl Sagan',
                'cover_image': 'https://picsum.photos/seed/cosmos/400/520',
                'category': 'science',
                'description': 'A classic exploration of the universe and humanity’s place within it.',
                'price': '20.99',
                'stock': 12,
                'slug': 'cosmos',
            },
            {
                'title': 'Astrophysics for People in a Hurry',
                'author': 'Neil deGrasse Tyson',
                'cover_image': 'https://picsum.photos/seed/astrophysics/400/520',
                'category': 'science',
                'description': 'A swift, accessible tour through the most exciting discoveries in astrophysics.',
                'price': '18.25',
                'stock': 11,
                'slug': 'astrophysics-for-people-in-a-hurry',
            },
            {
                'title': 'The Body',
                'author': 'Bill Bryson',
                'cover_image': 'https://picsum.photos/seed/the-body/400/520',
                'category': 'science',
                'description': 'An extraordinary exploration of the human body in all its complexity and wonder.',
                'price': '19.50',
                'stock': 13,
                'slug': 'the-body',
            },
            {
                'title': 'The Lean Startup',
                'author': 'Eric Ries',
                'cover_image': 'https://picsum.photos/seed/lean-startup/400/520',
                'category': 'business',
                'description': 'How today’s entrepreneurs use continuous innovation to create radically successful businesses.',
                'price': '19.95',
                'stock': 20,
                'slug': 'the-lean-startup',
            },
            {
                'title': 'Good to Great',
                'author': 'Jim Collins',
                'cover_image': 'https://picsum.photos/seed/good-to-great/400/520',
                'category': 'business',
                'description': 'A practical approach to building companies that consistently outperform the market.',
                'price': '24.00',
                'stock': 14,
                'slug': 'good-to-great',
            },
            {
                'title': 'Zero to One',
                'author': 'Peter Thiel',
                'cover_image': 'https://picsum.photos/seed/zero-to-one/400/520',
                'category': 'business',
                'description': 'Notes on startups, innovation, and creating unique value in a competitive world.',
                'price': '18.99',
                'stock': 16,
                'slug': 'zero-to-one',
            },
            {
                'title': 'Start with Why',
                'author': 'Simon Sinek',
                'cover_image': 'https://picsum.photos/seed/start-with-why/400/520',
                'category': 'business',
                'description': 'Learn why great leaders inspire action by putting purpose first.',
                'price': '17.75',
                'stock': 17,
                'slug': 'start-with-why',
            },
            {
                'title': 'The Four Steps to the Epiphany',
                'author': 'Steve Blank',
                'cover_image': 'https://picsum.photos/seed/four-steps/400/520',
                'category': 'business',
                'description': 'A practical handbook for building startups that innovate and scale successfully.',
                'price': '23.50',
                'stock': 15,
                'slug': 'the-four-steps-to-the-epiphany',
            },
            {
                'title': 'Atomic Habits',
                'author': 'James Clear',
                'cover_image': 'https://picsum.photos/seed/atomic-habits/400/520',
                'category': 'self-improvement',
                'description': 'An easy & proven way to build good habits and break bad ones.',
                'price': '16.99',
                'stock': 15,
                'slug': 'atomic-habits',
            },
            {
                'title': 'The Power of Habit',
                'author': 'Charles Duhigg',
                'cover_image': 'https://picsum.photos/seed/power-of-habit/400/520',
                'category': 'self-improvement',
                'description': 'A deep dive into the science of how habits work and how to change them.',
                'price': '18.50',
                'stock': 14,
                'slug': 'the-power-of-habit',
            },
            {
                'title': 'Mindset',
                'author': 'Carol S. Dweck',
                'cover_image': 'https://picsum.photos/seed/mindset/400/520',
                'category': 'self-improvement',
                'description': 'A powerful guide to cultivating a growth mindset and reaching your potential.',
                'price': '17.25',
                'stock': 12,
                'slug': 'mindset',
            },
            {
                'title': 'Deep Work',
                'author': 'Cal Newport',
                'cover_image': 'https://picsum.photos/seed/deep-work/400/520',
                'category': 'self-improvement',
                'description': 'A modern strategy for mastering focused success in a distracted world.',
                'price': '19.25',
                'stock': 11,
                'slug': 'deep-work',
            },
            {
                'title': 'The Subtle Art of Not Giving a F*ck',
                'author': 'Mark Manson',
                'cover_image': 'https://picsum.photos/seed/subtle-art/400/520',
                'category': 'self-improvement',
                'description': 'A refreshingly honest guide to finding meaning through choice and values.',
                'price': '15.75',
                'stock': 13,
                'slug': 'the-subtle-art-of-not-giving-a-fck',
            },
            {
                'title': 'Steal Like an Artist',
                'author': 'Austin Kleon',
                'cover_image': 'https://picsum.photos/seed/steal-artist/400/520',
                'category': 'art-design',
                'description': 'A manifesto for creativity in a digital age with ten transformative principles.',
                'price': '14.99',
                'stock': 10,
                'slug': 'steal-like-an-artist',
            },
            {
                'title': 'The Design of Everyday Things',
                'author': 'Don Norman',
                'cover_image': 'https://picsum.photos/seed/design-everyday/400/520',
                'category': 'art-design',
                'description': 'A foundational book about how design shapes human experience.',
                'price': '19.99',
                'stock': 12,
                'slug': 'the-design-of-everyday-things',
            },
            {
                'title': 'Creative Confidence',
                'author': 'Tom Kelley & David Kelley',
                'cover_image': 'https://picsum.photos/seed/creative-confidence/400/520',
                'category': 'art-design',
                'description': 'A step-by-step guide to unleashing your creative potential.',
                'price': '18.00',
                'stock': 14,
                'slug': 'creative-confidence',
            },
            {
                'title': 'Show Your Work!',
                'author': 'Austin Kleon',
                'cover_image': 'https://picsum.photos/seed/show-your-work/400/520',
                'category': 'art-design',
                'description': 'A visual and practical guide for sharing your creative process with the world.',
                'price': '16.50',
                'stock': 11,
                'slug': 'show-your-work',
            },
            {
                'title': 'Logo Design Love',
                'author': 'David Airey',
                'cover_image': 'https://picsum.photos/seed/logo-design/400/520',
                'category': 'art-design',
                'description': 'A guide for creating iconic brand identities and memorable visual systems.',
                'price': '17.95',
                'stock': 10,
                'slug': 'logo-design-love',
            },
        ]

        created_categories = {}
        for category_data in categories:
            category, created = Category.objects.update_or_create(
                slug=category_data['slug'],
                defaults={'name': category_data['name']},
            )
            created_categories[category.slug] = category
            self.stdout.write(self.style.SUCCESS(f"Category loaded: {category.name}"))

        for book_data in books:
            category = created_categories[book_data['category']]
            # prefer an explicit cover_image; otherwise generate a category-themed Unsplash image
            cover_url = book_data.get('cover_image')
            if not cover_url:
                # use category and a short slug token to bias the Unsplash result
                token = book_data['slug'].split('-')[0]
                cover_url = f"https://source.unsplash.com/400x520/?{category.slug},book,{token}"

            book, created = Book.objects.update_or_create(
                slug=book_data['slug'],
                defaults={
                    'title': book_data['title'],
                    'author': book_data['author'],
                    'cover_image': cover_url,
                    'category': category,
                    'description': book_data['description'],
                    'price': book_data['price'],
                    'stock': book_data['stock'],
                    'available': True,
                },
            )
            self.stdout.write(self.style.SUCCESS(f"Book loaded: {book.title}"))

        self.stdout.write(self.style.SUCCESS('Sample bookstore data loaded successfully.'))
