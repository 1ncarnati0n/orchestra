test:
	python3 -m unittest discover -s tests -p "test_*.py" -t .

itest:
	python3 -m unittest tests.integration.db_orders

lint:
	shoplint app tests
