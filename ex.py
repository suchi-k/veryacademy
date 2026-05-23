# from pygments import highlight
# from pygments.formatters import TerminalFormatter
# from pygments.lexers import PostgresLexer
# from sqlparse import format

# from lome.models import Brand
# from django.db import connection, reset_queries

# Brand.objects.all().delete()
# Brand.objects.create(name='vinay',nickname='pichi')
# x = Brand.objects.filter(brand_id=1)

# sqlformatted = format(str(x.query), reindent=True)
# print(highlight(sqlformatted, PostgresLexer(), TerminalFormatter()))
# from lome.models import Brand
# Brand.objects.all()
# Brand.objects.all().delete()
# Brand.objects.create()