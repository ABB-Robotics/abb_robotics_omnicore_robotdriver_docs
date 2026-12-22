.. meta::
   :description: Online switching in OmniCore™ RobotDriver: moving the robot with Command Stream and
                 Position Guidance in turn, within one connection.

Online Switching
================

Online switching moves the robot with Command Stream and Position Guidance in turn, without
reconnecting. For example, a move brings the robot close to a part, Position Guidance follows the
part with a sensor, and a move takes the robot away again.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../_static/video/online-switching-poster.jpg"
            aria-label="A robot in a simulated cell picks and places blocks with moves. When the
                        mouse is pressed on the pad, the moves are discarded, and pose guidance
                        makes the robot follow the mouse in the xy plane. When the mouse is
                        released, guidance stops and the moves resume.">
       <source src="../_static/video/online-switching.mp4" type="video/mp4">
     </video>
     <figcaption>Moves pick and place the blocks. Pose guidance follows the mouse.</figcaption>
   </figure>

Command Stream and Position Guidance take turns:

* **To Position Guidance**: End the moves, then run Position Guidance.
* **To Command Stream**: Stop Position Guidance, then send the next moves.

.. important::

   Make sure no move is queued or active before Position Guidance runs. Starting Position Guidance
   during an active move can stop program execution and turn the motors off.

The following example moves to a start position, guides the robot, and then moves again:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         const rd::JointTarget home{{0.0f, 0.0f, 0.0f, 0.0f, 1.5708f, 0.0f}};

         // Command Stream: move to the start position, and wait until the move is done.
         robot.moveAbsJ(home, rd::v500, rd::fine);

         // Position Guidance: no move is queued or active any more.
         rd::JointGuidance guidance = robot.activateJointGuidance();
         guidance.run();

         // ... stream references ...

         guidance.stop();

         // Command Stream again.
         robot.moveAbsJ(home, rd::v500, rd::fine);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         home = rd.JointTarget(rd.RobotJointPositions(0.0, 0.0, 0.0, 0.0, 1.5708, 0.0))

         # Command Stream: move to the start position, and wait until the move is done.
         robot.move_abs_j(home, rd.v500, rd.fine)

         # Position Guidance: no move is queued or active any more.
         guidance = robot.activate_joint_guidance()
         guidance.run()

         # ... stream references ...

         guidance.stop()

         # Command Stream again.
         robot.move_abs_j(home, rd.v500, rd.fine)
