import os
import django
from django.utils.text import slugify

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from services.models import Service
from reviews.models import Review
from contacts.models import Contact
from pages.models import Advantage, FAQ

def create_services():
    """Создание услуг"""
    services = [
        {
            'name': 'Займ под залог золота',
            'short_description': 'Быстрый займ под залог ювелирных изделий',
            'full_description': 'Оценим золото любой пробы. Выдаем до 90% от стоимости. Процентная ставка от 0.3% в день.',
            'interest_rate': 0.3,
            'min_amount': 1000.00,
            'max_amount': 500000.00,
            'min_term': 7,
            'max_term': 30,
            'order': 1
        },
        {
            'name': 'Займ под залог техники',
            'short_description': 'Ноутбуки, телефоны, планшеты, фотоаппараты',
            'full_description': 'Принимаем современную технику в рабочем состоянии. Оценка за 5 минут.',
            'interest_rate': 0.4,
            'min_amount': 1000.00,
            'max_amount': 200000.00,
            'min_term': 7,
            'max_term': 30,
            'order': 2
        },
        {
            'name': 'Займ под залог автомобиля',
            'short_description': 'Автоломбард - деньги под залог авто',
            'full_description': 'Оставляете авто на стоянке, получаете деньги. Страхование включено.',
            'interest_rate': 0.25,
            'min_amount': 50000.00,
            'max_amount': 2000000.00,
            'min_term': 7,
            'max_term': 90,
            'order': 3
        },
        {
            'name': 'Займ под залог недвижимости',
            'short_description': 'Деньги под залог квартиры или дома',
            'full_description': 'Длительные сроки, низкие проценты. Оценка бесплатно.',
            'interest_rate': 0.15,
            'min_amount': 300000.00,
            'max_amount': 10000000.00,
            'min_term': 30,
            'max_term': 365,
            'order': 4
        }
    ]
    
    created_count = 0
    for service_data in services:
        # Генерируем slug из названия
        slug = slugify(service_data['name'])
        
        # Проверяем уникальность и добавляем суффикс если нужно
        original_slug = slug
        counter = 1
        while Service.objects.filter(slug=slug).exists():
            slug = f"{original_slug}-{counter}"
            counter += 1
        
        # Создаём или получаем услугу
        obj, created = Service.objects.get_or_create(
            name=service_data['name'],
            defaults={
                'slug': slug,
                'short_description': service_data['short_description'],
                'full_description': service_data['full_description'],
                'interest_rate': service_data['interest_rate'],
                'min_amount': service_data['min_amount'],
                'max_amount': service_data['max_amount'],
                'min_term': service_data['min_term'],
                'max_term': service_data['max_term'],
                'order': service_data['order'],
                'is_active': True
            }
        )
        
        # Если объект уже существовал, но slug не задан - обновляем
        if not created and not obj.slug:
            obj.slug = slug
            obj.save()
            print(f"  ↳ Обновлен slug для '{obj.name}': {obj.slug}")
        
        if created:
            created_count += 1
            print(f"  ↳ Создана услуга '{obj.name}' с slug: {obj.slug}")
    
    print(f"✅ Создано {created_count} услуг (всего: {Service.objects.count()})")

def create_reviews():
    """Создание отзывов"""
    reviews = [
        {
            'client_name': 'Алексей Петров',
            'client_phone': '+79991234567',
            'text': 'Обращался с золотыми украшениями. Оценили честно, деньги дали сразу. Через месяц выкупил обратно. Всё отлично!',
            'rating': 5,
            'is_published': True
        },
        {
            'client_name': 'Елена Смирнова',
            'client_phone': '+79997654321',
            'text': 'Срочно понадобились деньги на ремонт. Оставила ноутбук. Проценты адекватные, персонал вежливый. Спасибо!',
            'rating': 5,
            'is_published': True
        },
        {
            'client_name': 'Дмитрий Иванов',
            'client_phone': '+79995551234',
            'text': 'Всё хорошо, но хотелось бы побыстрее оценку. Ждал 20 минут.',
            'rating': 4,
            'is_published': True
        },
        {
            'client_name': 'Ольга Сидорова',
            'client_phone': '+79994445566',
            'text': 'Очень выручили! Деньги нужны были срочно, оформили быстро без лишних вопросов.',
            'rating': 5,
            'is_published': False  # Неопубликованный для проверки модерации
        },
        {
            'client_name': 'Михаил Козлов',
            'client_phone': '+79993332211',
            'text': 'Отличный сервис, хорошие условия. Буду рекомендовать друзьям.',
            'rating': 5,
            'is_published': True
        }
    ]
    
    created_count = 0
    for review_data in reviews:
        obj, created = Review.objects.get_or_create(
            client_name=review_data['client_name'],
            client_phone=review_data['client_phone'],
            text=review_data['text'],
            defaults={
                'rating': review_data['rating'],
                'is_published': review_data['is_published']
            }
        )
        if created:
            created_count += 1
    
    print(f"✅ Создано {created_count} отзывов (всего: {Review.objects.filter(is_published=True).count()} опубликовано, {Review.objects.count()} всего)")

def create_contacts():
    """Создание контактов"""
    # Сначала удаляем все старые контакты
    Contact.objects.all().delete()
    
    contact = Contact.objects.create(
        phone_primary='+7 (999) 123-45-67',
        email='info@lombard.ru',
        address='г. Москва, ул. Тверская, д. 15',
        work_hours_weekdays='09:00 - 21:00',
        work_hours_weekend='10:00 - 18:00'
    )
    # Устанавливаем is_active через save() метод
    contact.is_active = True
    contact.save()
    
    print(f"✅ Контакты созданы: {contact.phone_primary}")

def create_advantages():
    """Создание преимуществ"""
    advantages = [
        {
            'title': 'Быстрое оформление',
            'description': 'Всего 10 минут - и деньги у вас. Минимум документов, максимум удобства.',
            'icon': 'bi-lightning-charge',
            'order': 1
        },
        {
            'title': 'Высокая оценка',
            'description': 'До 90% от рыночной стоимости. Работаем с любыми ювелирными изделиями и техникой.',
            'icon': 'bi-graph-up',
            'order': 2
        },
        {
            'title': 'Прозрачные условия',
            'description': 'Никаких скрытых комиссий. Все условия прописаны в договоре.',
            'icon': 'bi-file-text',
            'order': 3
        },
        {
            'title': 'Работаем круглосуточно',
            'description': 'Онлайн-заявки принимаем 24/7. Ответ в течение 15 минут.',
            'icon': 'bi-clock',
            'order': 4
        },
        {
            'title': 'Профессиональная оценка',
            'description': 'Оценщики с многолетним опытом работы с любыми видами имущества.',
            'icon': 'bi-award',
            'order': 5
        }
    ]
    
    created_count = 0
    for adv_data in advantages:
        obj, created = Advantage.objects.get_or_create(
            title=adv_data['title'],
            defaults={
                'description': adv_data['description'],
                'icon': adv_data['icon'],
                'order': adv_data['order']
            }
        )
        if created:
            created_count += 1
    
    print(f"✅ Создано {created_count} преимуществ (всего: {Advantage.objects.count()})")

def create_faq():
    """Создание вопросов-ответов"""
    faqs = [
        {
            'question': 'Какие документы нужны для получения займа?',
            'answer': 'Достаточно паспорта гражданина РФ. Для крупных сумм может потребоваться второй документ.',
            'order': 1,
            'is_active': True
        },
        {
            'question': 'Как быстро я получу деньги?',
            'answer': 'После оценки имущества - сразу наличными. Обычно процесс занимает 10-15 минут.',
            'order': 2,
            'is_active': True
        },
        {
            'question': 'Что будет, если не вернуть деньги вовремя?',
            'answer': 'Мы предложим продлить договор. Если ситуация затягивается, имущество переходит в собственность ломбарда согласно договору.',
            'order': 3,
            'is_active': True
        },
        {
            'question': 'Можно ли продлить договор?',
            'answer': 'Да, можно продлить, оплатив проценты за истекший период. Для этого нужно прийти в офис до даты окончания договора.',
            'order': 4,
            'is_active': True
        },
        {
            'question': 'Какое имущество принимаете?',
            'answer': 'Золото, серебро, платина, бытовая техника, электроника, автомобили, недвижимость. Полный список уточняйте у менеджеров.',
            'order': 5,
            'is_active': True
        },
        {
            'question': 'Есть ли скрытые комиссии?',
            'answer': 'Нет, мы работаем абсолютно прозрачно. В договоре указана только сумма займа и проценты за пользование.',
            'order': 6,
            'is_active': True
        }
    ]
    
    created_count = 0
    for faq_data in faqs:
        obj, created = FAQ.objects.get_or_create(
            question=faq_data['question'],
            defaults={
                'answer': faq_data['answer'],
                'order': faq_data['order'],
                'is_active': faq_data['is_active']
            }
        )
        if created:
            created_count += 1
    
    print(f"✅ Создано {created_count} FAQ (всего: {FAQ.objects.filter(is_active=True).count()} активных)")

def check_data():
    """Проверка созданных данных"""
    print("\n📊 СТАТИСТИКА:")
    print(f"   - Услуг: {Service.objects.count()}")
    for service in Service.objects.all():
        print(f"     • {service.name} -> /services/{service.slug}/")
    
    print(f"\n   - Отзывов: {Review.objects.count()} всего, {Review.objects.filter(is_published=True).count()} опубликовано")
    print(f"   - Преимуществ: {Advantage.objects.count()}")
    print(f"   - FAQ: {FAQ.objects.filter(is_active=True).count()} активных, {FAQ.objects.count()} всего")
    print(f"   - Контактов: {Contact.objects.count()}")

from django.contrib.auth.models import User
from datetime import date, timedelta


from services.models import Service
from reviews.models import Review
from contacts.models import Contact
from pages.models import Advantage, FAQ
from clients.models import Client
from items.models import Item, ItemCategory
from contracts.models import Contract, ContractHistory

def create_users_and_clients():
    """Создание пользователей и клиентов"""
    print("\n👥 Создание клиентов...")
    
    clients_data = [
        {
            'username': 'ivanov',
            'password': 'test123',
            'full_name': 'Иванов Иван Петрович',
            'phone': '+79011234567',
            'email': 'ivanov@mail.ru',
            'passport_series': '4512',
            'passport_number': '345678',
            'passport_issued': 'ОВД Тверской район г. Москвы',
            'passport_date': date(2015, 5, 20),
            'registration_address': 'г. Москва, ул. Тверская, д. 10, кв. 45',
            'birth_date': date(1990, 3, 15),
            'inn': '770112345678'
        },
        {
            'username': 'petrova',
            'password': 'test123',
            'full_name': 'Петрова Елена Сергеевна',
            'phone': '+79021234567',
            'email': 'petrova@yandex.ru',
            'passport_series': '4513',
            'passport_number': '456789',
            'passport_issued': 'ОВД Арбат г. Москвы',
            'passport_date': date(2016, 8, 10),
            'registration_address': 'г. Москва, ул. Арбат, д. 25, кв. 12',
            'birth_date': date(1985, 7, 22),
            'inn': '770212345679'
        },
        {
            'username': 'sidorov',
            'password': 'test123',
            'full_name': 'Сидоров Алексей Викторович',
            'phone': '+79031234567',
            'email': 'sidorov@gmail.com',
            'passport_series': '4514',
            'passport_number': '567890',
            'passport_issued': 'ОВД Хамовники г. Москвы',
            'passport_date': date(2017, 3, 15),
            'registration_address': 'г. Москва, ул. Пречистенка, д. 30, кв. 8',
            'birth_date': date(1988, 11, 3),
            'inn': '770312345680'
        },
        {
            'username': 'nikolaeva',
            'password': 'test123',
            'full_name': 'Николаева Анна Дмитриевна',
            'phone': '+79041234567',
            'email': 'nikolaeva@bk.ru',
            'passport_series': '4515',
            'passport_number': '678901',
            'passport_issued': 'ОВД Замоскворечье г. Москвы',
            'passport_date': date(2018, 11, 5),
            'registration_address': 'г. Москва, ул. Пятницкая, д. 15, кв. 3',
            'birth_date': date(1992, 9, 18),
            'inn': '770412345681'
        }
    ]
    
    created_count = 0
    for data in clients_data:
        # Создаем пользователя
        user, user_created = User.objects.get_or_create(
            username=data['username'],
            defaults={
                'email': data['email'],
                'is_active': True
            }
        )
        if user_created:
            user.set_password(data['password'])
            user.save()
        
        # Создаем клиента
        client, client_created = Client.objects.get_or_create(
            user=user,
            defaults={
                'full_name': data['full_name'],
                'phone': data['phone'],
                'email': data['email'],
                'passport_series': data['passport_series'],
                'passport_number': data['passport_number'],
                'passport_issued': data['passport_issued'],
                'passport_date': data['passport_date'],
                'registration_address': data['registration_address'],
                'actual_address': data['registration_address'],  # копируем
                'birth_date': data['birth_date'],
                'inn': data['inn']
            }
        )
        
        if client_created:
            created_count += 1
            print(f"  ↳ Создан клиент: {client.full_name}")
    
    print(f"✅ Создано {created_count} клиентов (всего: {Client.objects.count()})")
    return Client.objects.all()

def create_categories():
    """Создание категорий имущества"""
    print("\n📦 Создание категорий имущества...")
    
    categories = [
        {'name': 'Ювелирные изделия', 'slug': 'jewelry', 'description': 'Золото, серебро, платина'},
        {'name': 'Бытовая техника', 'slug': 'electronics', 'description': 'Ноутбуки, телефоны, планшеты'},
        {'name': 'Автомобили', 'slug': 'cars', 'description': 'Легковые автомобили'},
        {'name': 'Недвижимость', 'slug': 'realty', 'description': 'Квартиры, дома, коммерческая недвижимость'},
        {'name': 'Часы', 'slug': 'watches', 'description': 'Наручные часы'},
    ]
    
    created_count = 0
    for cat_data in categories:
        cat, created = ItemCategory.objects.get_or_create(
            slug=cat_data['slug'],
            defaults={
                'name': cat_data['name'],
                'description': cat_data['description']
            }
        )
        if created:
            created_count += 1
            print(f"  ↳ Создана категория: {cat.name}")
    
    print(f"✅ Создано {created_count} категорий (всего: {ItemCategory.objects.count()})")
    return ItemCategory.objects.all()

def create_items(clients, categories):
    """Создание залогового имущества"""
    print("\n💎 Создание залогового имущества...")
    
    # Получаем категории по slug
    jewelry = categories.get(slug='jewelry')
    electronics = categories.get(slug='electronics')
    cars = categories.get(slug='cars')
    watches = categories.get(slug='watches')
    
    items_data = [
        # Для Иванова
        {
            'client': clients[0],
            'category': jewelry,
            'name': 'Кольцо золотое 585 пробы',
            'description': 'Кольцо с бриллиантом, вес 5 грамм',
            'metal_type': 'золото 585',
            'weight': 5.0,
            'estimated_value': 45000.00,
            'condition': 'Отличное состояние, небольшие потертости'
        },
        {
            'client': clients[0],
            'category': watches,
            'name': 'Наручные часы Casio G-Shock',
            'description': 'Часы в хорошем состоянии, оригинал',
            'brand': 'Casio',
            'model': 'G-Shock GA-100',
            'estimated_value': 8000.00,
            'condition': 'Есть царапины на ремешке'
        },
        
        # Для Петровой
        {
            'client': clients[1],
            'category': electronics,
            'name': 'Ноутбук Apple MacBook Pro 13"',
            'description': 'MacBook Pro 2020, M1, 8GB RAM, 256GB SSD',
            'brand': 'Apple',
            'model': 'MacBook Pro A2338',
            'estimated_value': 65000.00,
            'condition': 'Отличное состояние, в комплекте зарядка'
        },
        {
            'client': clients[1],
            'category': jewelry,
            'name': 'Серьги золотые с изумрудами',
            'description': 'Серьги из красного золота 585 пробы',
            'metal_type': 'золото 585',
            'weight': 4.2,
            'estimated_value': 38000.00,
            'condition': 'Новые, в коробке'
        },
        
        # Для Сидорова
        {
            'client': clients[2],
            'category': cars,
            'name': 'Toyota Camry 2018',
            'description': 'Toyota Camry, 2018 год, 2.5 литра, автомат',
            'brand': 'Toyota',
            'model': 'Camry',
            'estimated_value': 1800000.00,
            'condition': 'Хорошее состояние, один владелец'
        },
        {
            'client': clients[2],
            'category': electronics,
            'name': 'iPhone 14 Pro Max',
            'description': 'iPhone 14 Pro Max, 256GB, фиолетовый',
            'brand': 'Apple',
            'model': 'iPhone 14 Pro Max',
            'estimated_value': 85000.00,
            'condition': 'Отличное, есть царапина на экране'
        },
        
        # Для Николаевой
        {
            'client': clients[3],
            'category': jewelry,
            'name': 'Браслет золотой панцирное плетение',
            'description': 'Браслет из золота 585 пробы, плетение "панцирь"',
            'metal_type': 'золото 585',
            'weight': 8.3,
            'estimated_value': 62000.00,
            'condition': 'Хорошее состояние'
        }
    ]
    
    created_count = 0
    for item_data in items_data:
        obj, created = Item.objects.get_or_create(
            name=item_data['name'],
            client=item_data['client'],
            defaults={
                'category': item_data['category'],
                'description': item_data['description'],
                'metal_type': item_data.get('metal_type', ''),
                'weight': item_data.get('weight'),
                'brand': item_data.get('brand', ''),
                'model': item_data.get('model', ''),
                'estimated_value': item_data['estimated_value'],
                'condition': item_data['condition']
            }
        )
        if created:
            created_count += 1
            print(f"  ↳ Создано имущество: {obj.name} ({obj.estimated_value} ₽)")
    
    print(f"✅ Создано {created_count} предметов имущества (всего: {Item.objects.count()})")
    return Item.objects.all()

def create_contracts(clients, items, services):
    """Создание договоров займа"""
    print("\n📄 Создание договоров...")
    
    services_dict = {s.name: s for s in services}
    
    contracts_data = [
        # Активные договоры
        {
            'client': clients[0],
            'item': items[0],  # Кольцо
            'service': services_dict['Займ под залог золота'],
            'loan_amount': 40000.00,
            'interest_rate': 0.3,
            'issue_date': date.today() - timedelta(days=5),
            'return_date': date.today() + timedelta(days=25),
            'status': 'active'
        },
        {
            'client': clients[0],
            'item': items[1],  # Часы
            'service': services_dict['Займ под залог техники'],
            'loan_amount': 6000.00,
            'interest_rate': 0.4,
            'issue_date': date.today() - timedelta(days=10),
            'return_date': date.today() + timedelta(days=20),
            'status': 'active'
        },
        {
            'client': clients[1],
            'item': items[2],  # MacBook
            'service': services_dict['Займ под залог техники'],
            'loan_amount': 50000.00,
            'interest_rate': 0.4,
            'issue_date': date.today() - timedelta(days=15),
            'return_date': date.today() + timedelta(days=15),
            'status': 'active'
        },
        
        # Выкупленный договор
        {
            'client': clients[1],
            'item': items[3],  # Серьги
            'service': services_dict['Займ под залог золота'],
            'loan_amount': 30000.00,
            'interest_rate': 0.3,
            'issue_date': date.today() - timedelta(days=60),
            'return_date': date.today() - timedelta(days=30),
            'status': 'paid',
            'paid_amount': 32700.00,
            'paid_date': date.today() - timedelta(days=30)
        },
        
        # Просроченный договор
        {
            'client': clients[2],
            'item': items[4],  # Toyota
            'service': services_dict['Займ под залог автомобиля'],
            'loan_amount': 1500000.00,
            'interest_rate': 0.25,
            'issue_date': date.today() - timedelta(days=100),
            'return_date': date.today() - timedelta(days=10),
            'status': 'overdue'
        },
        
        # Еще активный
        {
            'client': clients[3],
            'item': items[6],  # Браслет
            'service': services_dict['Займ под залог золота'],
            'loan_amount': 50000.00,
            'interest_rate': 0.3,
            'issue_date': date.today() - timedelta(days=2),
            'return_date': date.today() + timedelta(days=28),
            'status': 'active'
        }
    ]
    
    created_count = 0
    for i, contract_data in enumerate(contracts_data, 1):
        # Генерируем номер договора
        contract_number = f"Д-{date.today().year}-{i:04d}"
        
        # Расчет суммы к возврату
        days = (contract_data['return_date'] - contract_data['issue_date']).days
        total_return = contract_data['loan_amount'] * (1 + contract_data['interest_rate']/100 * days)
        
        contract, created = Contract.objects.get_or_create(
            contract_number=contract_number,
            defaults={
                'client': contract_data['client'],
                'item': contract_data['item'],
                'service': contract_data['service'],
                'loan_amount': contract_data['loan_amount'],
                'interest_rate': contract_data['interest_rate'],
                'issue_date': contract_data['issue_date'],
                'return_date': contract_data['return_date'],
                'total_return': round(total_return, 2),
                'status': contract_data['status'],
                'paid_amount': contract_data.get('paid_amount', 0),
                'paid_date': contract_data.get('paid_date', None)
            }
        )
        
        if created:
            created_count += 1
            print(f"  ↳ Создан договор {contract_number}: {contract.client.full_name} - {contract.loan_amount}₽")
            
            # Добавляем запись в историю
            ContractHistory.objects.create(
                contract=contract,
                status=contract.status,
                comment="Договор создан автоматически"
            )
    
    print(f"✅ Создано {created_count} договоров (всего: {Contract.objects.count()})")
    print(f"   - Активных: {Contract.objects.filter(status='active').count()}")
    print(f"   - Просроченных: {Contract.objects.filter(status='overdue').count()}")
    print(f"   - Выкупленных: {Contract.objects.filter(status='paid').count()}")

# Остальные функции create_services, create_reviews и т.д. остаются без изменений
# ...

def check_data():
    """Проверка всех созданных данных"""
    print("\n" + "="*60)
    print("📊 ПОЛНАЯ СТАТИСТИКА:")
    print("="*60)
    
    print(f"\n👥 КЛИЕНТЫ: {Client.objects.count()}")
    for client in Client.objects.all():
        print(f"   • {client.full_name} - {client.phone}")
    
    print(f"\n📦 КАТЕГОРИИ ИМУЩЕСТВА: {ItemCategory.objects.count()}")
    for cat in ItemCategory.objects.all():
        print(f"   • {cat.name}")
    
    print(f"\n💎 ИМУЩЕСТВО: {Item.objects.count()}")
    for item in Item.objects.all()[:5]:  # покажем первые 5
        print(f"   • {item.name} - {item.estimated_value}₽")
    
    print(f"\n📄 ДОГОВОРЫ: {Contract.objects.count()}")
    print(f"   • Активных: {Contract.objects.filter(status='active').count()}")
    print(f"   • Просроченных: {Contract.objects.filter(status='overdue').count()}")
    print(f"   • Выкупленных: {Contract.objects.filter(status='paid').count()}")
    
    # Покажем несколько договоров
    print("\n   Примеры договоров:")
    for contract in Contract.objects.all()[:3]:
        status_emoji = {
            'active': '🟢',
            'overdue': '🔴',
            'paid': '✅',
            'foreclosed': '⚫',
            'cancelled': '⚪'
        }.get(contract.status, '⚪')
        
        print(f"   {status_emoji} {contract.contract_number}: {contract.client.full_name} - {contract.loan_amount}₽")
        if contract.status == 'active':
            print(f"      Текущий долг: {contract.current_debt()}₽")
    
    print(f"\n🔧 УСЛУГИ: {Service.objects.count()}")
    print(f"💬 ОТЗЫВЫ: {Review.objects.count()} (опубликовано: {Review.objects.filter(is_published=True).count()})")
    print(f"⭐ ПРЕИМУЩЕСТВА: {Advantage.objects.count()}")
    print(f"❓ FAQ: {FAQ.objects.count()}")
    print(f"📞 КОНТАКТЫ: {Contact.objects.count()}")

if __name__ == '__main__':
    print("🚀 Начинаем заполнение базы тестовыми данными...")
    print("="*60)
    
    # Создаем все в правильном порядке
    create_services()
    create_reviews()
    create_contacts()
    create_advantages()
    create_faq()
    
    # Новые модели
    clients = create_users_and_clients()
    categories = create_categories()
    items = create_items(list(clients), categories)
    
    # Получаем услуги для договоров
    services = Service.objects.all()
    create_contracts(list(clients), list(items), services)
    
    print("="*60)
    check_data()
    
    print("\n" + "="*60)
    print("🎉 БАЗА ДАННЫХ УСПЕШНО ЗАПОЛНЕНА!")
    print("="*60)
    print("\n📌 Тестовые пользователи:")
    print("   • Логин: ivanov, Пароль: test123")
    print("   • Логин: petrova, Пароль: test123")
    print("   • Логин: sidorov, Пароль: test123")
    print("   • Логин: nikolaeva, Пароль: test123")
    print("\n🔗 Ссылки:")
    print("   • Сайт: http://127.0.0.1:8000")
    print("   • Админка: http://127.0.0.1:8000/admin")
    print("   • Профиль: http://127.0.0.1:8000/clients/profile/ (после входа)")