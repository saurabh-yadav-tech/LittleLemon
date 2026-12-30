from django.test import TestCase
from .models import Menu
from .serializers import MenuSerializer

class MenuViewTest(TestCase):
    def setUp(self):
        Menu.objects.create(title="Pizza", price=12.50, inventory=10)
        Menu.objects.create(title="Burger", price=8.00, inventory=20)

    def test_getall(self):
        items = Menu.objects.all()
        serializer = MenuSerializer(items, many=True)
        response = self.client.get('/restaurant/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, serializer.data)
