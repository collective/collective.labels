from collective.labels.testing import LABELS_FUNCTIONAL_TESTING
from plone import api
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from plone.portlets.interfaces import IPortletAssignmentMapping
from plone.portlets.interfaces import IPortletManager
from plone.portlets.interfaces import IPortletType
from plone.registry.interfaces import IRegistry
from unittest import TestCase
from zope.component import getMultiAdapter
from zope.component import getUtility
from zope.component import queryUtility

BUNDLE = "plone.bundles/collective.labels.base.enabled"
PORTLET = "collective.labels.labeljar"
ASSIGNMENT = "collective-labels-labeljar"


class TestUninstall(TestCase):
    layer = LABELS_FUNCTIONAL_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        self.setup = api.portal.get_tool("portal_setup")
        self.catalog = api.portal.get_tool("portal_catalog")
        self.registry = getUtility(IRegistry)

    def assignments(self):
        manager = getUtility(IPortletManager, "plone.leftcolumn", self.portal)
        return list(
            getMultiAdapter((self.portal, manager), IPortletAssignmentMapping).keys()
        )

    def test_uninstall_then_reinstall(self):
        self.assertIn("labels", self.catalog.indexes())
        self.assertTrue(self.registry[BUNDLE])
        self.assertIsNotNone(queryUtility(IPortletType, name=PORTLET))
        self.assertIn(ASSIGNMENT, self.assignments())

        self.setup.runAllImportStepsFromProfile(
            "profile-collective.labels:uninstall", ignore_dependencies=True
        )
        self.assertNotIn("labels", self.catalog.indexes())
        self.assertFalse(self.registry[BUNDLE])
        self.assertIsNone(queryUtility(IPortletType, name=PORTLET))
        self.assertNotIn(ASSIGNMENT, self.assignments())

        self.setup.runAllImportStepsFromProfile(
            "profile-collective.labels:default", ignore_dependencies=True
        )
        self.assertIn("labels", self.catalog.indexes())
        self.assertTrue(self.registry[BUNDLE])
        self.assertIsNotNone(queryUtility(IPortletType, name=PORTLET))
        self.assertIn(ASSIGNMENT, self.assignments())
