'''
wget https://repo1.maven.org/maven2/com/github/tomakehurst/wiremock-standalone/2.27.2/wiremock-standalone-2.27.2.jar
java -jar wiremock-standalone-2.27.2.jar --port 8080
pip install requests pytest wiremock
'''

from wiremock.client import *
import pytest

@pytest.fixture(scope='function')
def setup_method():
    Mappings.reset_mappings()


