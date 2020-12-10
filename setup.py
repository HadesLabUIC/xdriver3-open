from setuptools import setup
setup(
  name = 'xdriver', # package name folder
  packages = ['xdriver'],   # package name
  package_dir = { 'xdriver' : '../xdriver' }, # package directory
  version = '0.1', # version number
  license= None, # License e.g. 'MIT', "GPL2.0"
  description = '',   # Package descriptin
  author = 'Kostas Drakonakis',
  author_email = 'kostasdrk@ics.forth.gr',
  url = '', # Github URL, e.g. https://github.com/user/reponame
  download_url = '', # Github download url, e.g. https://github.com/user/reponame/archive/v_01.tar.gz
  keywords = ['selenium', 'browser', 'automation', 'security'],
  install_requires = [ # Dependencies
          'selenium==3.14.1',
          'Faker==0.8.13',
          'PyVirtualDisplay==0.2.1',
          'googletrans==2.4.0',
          'tldextract==2.2.0',
          'python-dateutil==2.4.0',
          'psutil==5.6.5'
      ],
  dependency_links = [ # Dependencies not in PyPI
  ],
  classifiers = [
    'Development Status :: 3 - Alpha',  # Pick from "3 - Alpha", "4 - Beta" or "5 - Production/Stable" as current state of the package
    'Intended Audience :: Security Researchers, Security Engineers', # Targeted audience
    'Topic :: Software Development :: ?',
    'License :: OSI Approved :: ?',   # Same as before
    'Programming Language :: Python :: 2.7' # Supported python versions
  ],
)
