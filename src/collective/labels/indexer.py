from collective.labels.interfaces import ILabeling
from collective.labels.interfaces import ILabelSupport
from plone.indexer.decorator import indexer


@indexer(ILabelSupport)
def labels(obj):
    try:
        labeling = ILabeling(obj)
    except LookupError:
        # ILabelSupport object outside any ILabelRoot: no label jar, no labels.
        return ["_"]
    labels = []
    for label_id in labeling.storage:
        try:
            label = labeling.jar.get(label_id)
            if label["by_user"]:
                if len(labeling.storage[label_id]):
                    # if at least one user has selected the label, we add it
                    labels.append(label_id)
                    # add each combination user:label
                    for user_id in labeling.storage[label_id]:
                        labels.append(f"{user_id}:{label_id}")
            else:
                labels.append(label_id)
        except KeyError:
            pass
    # store something when no label. Query with 'not' in ZCatalog>=3 will retrieve it.
    if not labels:
        return ["_"]
    return labels
