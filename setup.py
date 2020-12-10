from setuptools import setup
setup(
  name = 'xdriver', # package name folder
  packages = ['xdriver'],   # package name
  package_dir = { 'xdriver' : '../xdriver3-open' }, # package directory
  version = '0.1', # version number
  license= None, # License e.g. 'MIT', "GPL2.0"
  description = '',   # Package descriptin
  author = 'Kostas Drakonakis',
  author_email = 'kostasdrk@ics.forth.gr',
  url = '', # Github URL, e.g. https://github.com/user/reponame
  download_url = 'https://gitlab.com/kostasdrk/xdriver3-open/', # Github download url, e.g. https://github.com/user/reponame/archive/v_01.tar.gz
  keywords = ['selenium', 'browser', 'automation', 'security'],
  install_requires = [ # Dependencies
          "tldextract",
          "Faker",
          "PyVirtualDisplay",
          "psutil",
          "requests",
          "googletrans",
          "selenium",
          "mime",
          "beautifulsoup4"
      ],
  dependency_links = [ # Dependencies not in PyPI
  ],
  classifiers = [
    'Development Status :: 4 - Beta',  # Pick from "3 - Alpha", "4 - Beta" or "5 - Production/Stable" as current state of the package
    'Intended Audience :: Security Researchers, Security Engineers', # Targeted audience
    'Topic :: Software Development :: ?',
    'License :: OSI Approved :: ?',   # Same as before
    'Programming Language :: Python :: 3.8' # Supported python versions
  ],
)
