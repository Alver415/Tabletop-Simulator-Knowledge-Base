Tags are named labels that control which objects a zone or snap point interacts with. They are not folders, and they do not change collisions or make objects stack together.

For example, give a hand zone the tag `Player cards` and apply that tag to the cards it should collect. Cards without that tag will be ignored by that hand zone.


## Standard Interaction Rules
Tags govern interaction between `features` (Zones, Snap-Points, etc.) and `objects` (Cards, Dice, etc.).

* If the feature has _no_ tags, then it will interact with every object, regardless of what tags the object has.
* If the feature has _one or more_ tags, then it will interact only with objects which share at least one of those tags.

### Features which utilize tags

* Hidden Zones
* Randomize Zones
* Hand Zones
* Fog of War Zones
* Layout Zones
* Scripting Zones
* Snap Points

---

## Tagging
To change an object's tags, right-click it and select **Tags**. The same editor is available for zones and snap points.

* Use **Search** to find a tag, then click its checkbox to apply or remove it.
* For multiple selected objects, a mixed checkbox means only some of them have that tag. Checking it applies the tag to all selected objects; unchecking it removes the tag from all of them.
* The host can use **Add Tag** to create a named tag and apply it to the current target.
* **Manage Tags** opens the host's table-wide tag list. Use **Back** or Escape to return to the target's tags.
* The **?** in the window header opens this article.

!!!note
    Only the host may create or delete tags. Promoted players may apply or remove existing tags, subject to the target's permissions.

### Snap Point Creation Tags

Use **Tags** in the Snap tool options to choose the tags for new snap points. These defaults apply to snap points created afterward; they do not change existing snap points. An existing snap point's tags can be edited separately.

## Object-Object Interactions

By default tags do not affect how objects interact with each other; however you may add such functionality with scripting.  For example, the following script will add tag checking to objects entering containers, using the standard interaction rules described above.  It will also add all the container tags to an object when the object is removed from the container.

```lua
function tryObjectEnterContainer(container, object)

    allow_interaction = not container.hasAnyTag() or container.hasMatchingTag(object)
    -- The above is the standard tag interaction rule:
    -- If the 'feature' does not have any tags, or if the
    -- feature and object share a tag.

    return allow_interaction
end

function onObjectLeaveContainer(container, object)
    for i, tag in pairs(container.getTags()) do
        object.addTag(tag)
    end
end

```

---

## Edit Tags Window

The host can open **Manage Tags** from the Modding menu or from an object's Tags window. Search filters the list of available tags.

Hovering over a tag highlights matching objects on the table. If objects were already selected when this view opened, highlighting is limited to that selection. Clicking a tag keeps its matching objects highlighted; clicking it again restores the original selection.

The Delete button asks for confirmation, then removes that tag from **all** objects and features that use it. This is a table-wide deletion, unlike unchecking a tag on a single target.
