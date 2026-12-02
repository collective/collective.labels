import os
from setuptools import setup, find_packages


version = '3.0.0.dev0'


tests_require = [
    'plone.app.testing',
    'transaction',
    'zope.configuration',
    ]


setup(name='collective.labels',
      version=version,
      description='A Plone addon for labels.',

      long_description=open('README.rst').read() + '\n' + \
          open(os.path.join('docs', 'HISTORY.txt')).read(),

      classifiers=[
        'Framework :: Plone',
        'Framework :: Plone :: 6.2',
        'Framework :: Plone :: Addon',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Libraries :: Python Modules',
        ],
      keywords='collective labels',
      author='4teamwork AG',
      author_email='mailto:info@4teamwork.ch',
      url='https://github.com/collective/collective.labels',

      license='GPL2',
      packages=find_packages(exclude=['ez_setup']),
      include_package_data=True,
      zip_safe=False,
      python_requires='>=3.11',

      install_requires=[
        'Acquisition',
        'Plone',
        'Products.CMFPlone',
        'Products.CMFCore',
        'Products.GenericSetup',
        'plone.api',
        'plone.app.portlets',
        'plone.i18n',
        'plone.indexer',
        'plone.portlets',
        'setuptools',
        'zExceptions',
        'zope.annotation',
        'zope.component',
        'zope.i18nmessageid',
        'zope.interface',
        ],

      tests_require=tests_require,
      extras_require=dict(tests=tests_require),

      entry_points="""
      # -*- Entry points: -*-
      [z3c.autoinclude.plugin]
      target = plone
      """,
      )
