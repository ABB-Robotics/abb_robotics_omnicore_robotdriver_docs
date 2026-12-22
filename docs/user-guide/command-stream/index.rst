.. meta::
   :description: Command Stream in OmniCore™ RobotDriver: sending RAPID-style moves and other
                 commands for the controller to plan and execute.

Command Stream
==============

With Command Stream, your program sends RAPID-style moves and other commands to the controller. The
controller buffers, plans and executes them according to send order and priority.

.. toctree::
   :maxdepth: 1
   :hidden:

   command-execution
   command-lifecycle
   concurrency-and-synchronization
   motion-commands
   path-control
   reading-the-position
   command-errors

.. rubric:: A Simple Pick-and-Place Example

This simple example picks a part and places it. ``pre_pick``, ``pick``, ``pre_place`` and ``place``
are targets that your program defines, and ``<gripper-output>`` is the digital output that closes
the gripper.

A complete application also waits for the gripper to open and close, and handles errors.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         // Move above the part, then down onto it.
         robot.moveL(pre_pick, rd::v1000, rd::z100);
         robot.moveL(pick, rd::v1000, rd::fine);

         // Close the gripper once the robot is at rest.
         robot.writeDigitalOutput("<gripper-output>", true);

         // Lift the part, move above the place position, then down.
         robot.moveL(pre_pick, rd::v1000, rd::z100);
         robot.moveL(pre_place, rd::v1000, rd::z100);
         robot.moveL(place, rd::v1000, rd::fine);

         // Open the gripper, then move away.
         robot.writeDigitalOutput("<gripper-output>", false);
         robot.moveL(pre_place, rd::v1000, rd::z100);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # Move above the part, then down onto it.
         robot.move_l(pre_pick, rd.v1000, rd.z100)
         robot.move_l(pick, rd.v1000, rd.fine)

         # Close the gripper once the robot is at rest.
         robot.write_digital_output("<gripper-output>", True)

         # Lift the part, move above the place position, then down.
         robot.move_l(pre_pick, rd.v1000, rd.z100)
         robot.move_l(pre_place, rd.v1000, rd.z100)
         robot.move_l(place, rd.v1000, rd.fine)

         # Open the gripper, then move away.
         robot.write_digital_output("<gripper-output>", False)
         robot.move_l(pre_place, rd.v1000, rd.z100)

This simple example shows the main points of using Command Stream:

* Blended ``moveL()`` calls wait for planner admission, but not for the move to finish.
* The controller plans the next move ahead, and blends through each ``z100`` zone.
* At ``pick`` and ``place``, the fine ``moveL()`` calls wait for successful completion, with the
  robot stopped at the target.
* Digital I/O is not synchronized with motion. Your program sets the output only after the
  preceding fine move call returns.

.. rubric:: Limitations

* Command Stream supports one robot.
* Commands cannot run while Position Guidance is running. Stop it with ``stop()`` first. See
  :doc:`../position-guidance/index`.

See also the :ref:`limitations that apply to every feature <limitations>`.
