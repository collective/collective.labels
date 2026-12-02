from collective.labels.testing import LABELS_FUNCTIONAL_TESTING
from plone import api
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from plone.registry.interfaces import IRegistry
from unittest import TestCase
from zope.component import getUtility

BUNDLE = "plone.bundles/collective.labels.base.enabled"


class TestUninstall(TestCase):
    layer = LABELS_FUNCTIONAL_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        self.setup = api.portal.get_tool("portal_setup")
        self.catalog = api.portal.get_tool("portal_catalog")
        self.registry = getUtility(IRegistry)

    def test_uninstall_then_reinstall(self):
        self.assertIn("labels", self.catalog.indexes())
        self.assertTrue(self.registry[BUNDLE])

        self.setup.runAllImportStepsFromProfile(
            "profile-collective.labels:uninstall", ignore_dependencies=True
        )
        self.assertNotIn("labels", self.catalog.indexes())
        self.assertFalse(self.registry[BUNDLE])

        self.setup.runAllImportStepsFromProfile(
            "profile-collective.labels:default", ignore_dependencies=True
        )
        self.assertIn("labels", self.catalog.indexes())
        self.assertTrue(self.registry[BUNDLE])
