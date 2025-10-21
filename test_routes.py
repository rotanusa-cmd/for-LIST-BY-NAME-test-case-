import unittest
from flask_api import status
from urllib.parse import quote_plus
from tests.factories import ProductFactory 

BASE_URL = "/products"

class TestProductRoutes(unittest.TestCase):
  

    def test_query_by_name(self):
      
      
        products = self._create_products(5)
        test_name = products[0].name

        name_count = len([p for p in products if p.name == test_name])

     
        response = self.client.get(
            BASE_URL, query_string=f"name={quote_plus(test_name)}"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

       
        data = response.get_json()
        self.assertEqual(len(data), name_count)

        for item in data:
            self.assertEqual(item["name"], test_name)
