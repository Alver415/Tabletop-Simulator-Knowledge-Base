Camera states enable you to save different camera views into save files (individual mods/games) and share them with everyone else in the room.

![Camera States](/img/camera-states/camera-states.png){: style="display:block; margin:0 auto;"}

##Creating Camera States
To save a camera state, move your camera where you want to save, then right click on a table or non-object and this will bring up the Global Contextual Menu. Click on Save Camera and choose the number you wish to save it into. The default keyboard shortcut is `Ctrl + number` (`Cmd + number` on Mac).

##Loading Camera States
To load up a camera save, open the Global Contextual Menu, click on Load Camera and choose the number. The default keyboard shortcut is `Ctrl + Shift + number` (`Cmd + Shift + number` on Mac). Both shortcuts use slots 0–9. Holding just Shift while typing a number over a deck draws that many cards from the bottom.

##Details
The host can right-click a saved position in Load Camera or Save Camera, type a name such as “Scoreboard”, and press Enter. Everyone at the table sees that name, including players who join later. Saving a new position in that slot keeps its name. Clearing the slot removes both the name and the position. Views in older saves use their numbered labels.

The host can use `camera_store_saved_positions` to keep a local preset of the table’s positions and names. Using `camera_restore_saved_positions` or `camera_clear_saved_positions` as the host updates the changed slots for connected players. Other players can use these commands for their own views.

Picture-in-picture window names are personal. Renaming a window only changes its title on your machine.

You can also change your default seat position (spacebar) so everyone is sharing the same view, by positioning where you want the camera to be and saving to slot 0. Now whenever anyone in the room presses the spacebar, they will all default to the same position. Users can change their own individual settings if they do not like the saved camera views.

<center>
    <video controls
        loop
        autoPlay
        muted
        src="/img/camera-states/state-example.webm">
        Sorry, your browser doesn't support embedded videos.
    </video>
</center>

---
