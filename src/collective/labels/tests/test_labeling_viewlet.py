from collective.labels.interfaces import ILabelSupport
from collective.labels.testing import LABELS_FUNCTIONAL_TESTING
from collective.labels.tests.browser import browsing
from collective.labels.tests.builders import Builder
from collective.labels.tests.builders import create
from plone import api
from plone.app.testing import login
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from plone.app.testing import TEST_USER_NAME
from unittest import TestCase
from zope.interface import alsoProvides

import transaction


class TestLabelingViewlet(TestCase):
    layer = LABELS_FUNCTIONAL_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        login(self.portal, TEST_USER_NAME)

        self.root = create(
            Builder("label root").with_labels(
                ("Label 1", "", False), ("Label 2", "", True)
            )
        )
        self.document = create(Builder("labelled page").within(self.root))

    @browsing
    def test_no_labeling_viewlet_if_no_available_labels(self, browser):
        no_label_root = create(Builder("label root"))
        no_label_document = create(Builder("labelled page").within(no_label_root))
        browser.open(no_label_document)
        self.assertFalse(browser.css("#labeling-viewlet"))

    @browsing
    def test_show_labeling_viewlet_if_available_labels(self, browser):
        browser.open(self.document)
        self.assertTrue(browser.css("#labeling-viewlet"))

    @browsing
    def test_users_with_permission_can_view_manage_link(self, browser):
        editor = create(Builder("user").with_roles("Editor"))
        browser.login(editor).open(self.document)
        self.assertTrue(browser.css("#labeling-viewlet #toggle-label-form"))
        self.assertTrue(browser.css("#labeling-viewlet .labelItem.pers-edit-1"))

    @browsing
    def test_users_without_permission_cant_view_manage_link(self, browser):
        reader = create(Builder("user").with_roles("Reader"))
        browser.login(reader).open(self.document)
        self.assertFalse(browser.css("#labeling-viewlet #toggle-label-form"))
        self.assertFalse(browser.css("#labeling-viewlet .labelItem.pers-edit-1"))

    @browsing
    def test_no_labeling_viewlet_outside_a_label_root(self, browser):
        # an ILabelSupport object with no ILabelRoot parent has no label jar:
        # the page renders, without the viewlet
        page = api.content.create(self.portal, "Document", id="loose", title="Loose")
        alsoProvides(page, ILabelSupport)
        transaction.commit()
        browser.login().open(page)
        self.assertFalse(browser.css("#labeling-viewlet"))
        # plone.app.viewletmanager catches viewlet errors and renders this text
        self.assertNotIn("error while rendering", browser.contents)
