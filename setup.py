from setuptools import find_namespace_packages
from setuptools import setup

import os

version = "3.0.0.dev0"


tests_require = [
    "Plone",
    "Zope",
    "lxml",
    "plone.app.testing",
    "plone.keyring",
    "plone.protect",
    "plone.registry",
    "plone.testing",
    "transaction",
    "WebTest",
    "zope.configuration",
]


setup(
    name="collective.labels",
    version=version,
    description="A Plone addon for labels.",
    long_description=open("README.rst").read()
    + "\n"
    + open(os.path.join("docs", "HISTORY.txt")).read(),
    long_description_content_type="text/x-rst",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Framework :: Plone",
        "Framework :: Plone :: 6.2",
        "Framework :: Plone :: Addon",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    keywords="collective labels",
    author="4teamwork AG",
    author_email="mailto:info@4teamwork.ch",
    url="https://github.com/collective/collective.labels",
    license="GPL2",
    package_dir={"": "src"},
    packages=find_namespace_packages("src", include=["collective", "collective.*"]),
    include_package_data=True,
    zip_safe=False,
    python_requires=">=3.11",
    install_requires=[
        "Acquisition",
        "Zope",
        "Products.CMFCore",
        "Products.GenericSetup",
        "plone.api",
        "persistent",
        "plone.app.layout",
        "plone.app.portlets",
        "plone.base",
        "plone.i18n",
        "plone.indexer",
        "plone.portlets",
        "zExceptions",
        "zope.annotation",
        "zope.component",
        "zope.i18nmessageid",
        "zope.interface",
    ],
    extras_require={"test": tests_require},
    entry_points="""
      # -*- Entry points: -*-
      [z3c.autoinclude.plugin]
      target = plone
      """,
)
