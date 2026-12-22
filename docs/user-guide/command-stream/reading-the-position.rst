.. meta::
   :description: Reading the position of the robot with OmniCore™ RobotDriver: cRobT for a single
                 read, and startCRobT and stopCRobT for a continuous read.

Reading the Position
====================

Reading the position returns where the robot is now, as a pose target. The target holds the TCP
pose of a given tool in a given work object, the arm configuration and the external axes. It can be
used directly as the target of a move.

Reading the position is used, for example:

* To record a position, and return to it later.
* To calculate a target relative to the current position.

The tool defaults to ``tool0`` and the work object to ``wobj0``.

The Read Commands
-----------------

.. list-table::
   :header-rows: 1
   :widths: 22 48 30
   :class: wrap

   * - Command
     - Effect
     - Returns
   * - ``cRobT()``
     - Reads the position once.
     - Once the read completes
   * - ``startCRobT()``
     - Starts a continuous read.
     - At once
   * - ``stopCRobT()``
     - Stops a continuous read.
     - At once

Read commands are priority commands, so they do not wait for the queued moves. If the robot is
moving, a reading is its position at that moment. See :doc:`command-execution`.

.. note::

   ``startCRobT()`` is sent to the controller once. The controller then returns a new reading on
   every command exchange, up to every 10 ms, until the read is stopped.

Read Once
---------

The following example records the position, and later returns to it:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // Read the TCP of tool0 in the world coordinate system.
         const rd::RobTarget start = robot.cRobT();

         // ... other moves ...

         // Return to the position that was read.
         robot.moveL(start, rd::v100, rd::fine);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         # Read the TCP of tool0 in the world coordinate system.
         start = robot.c_rob_t()

         # ... other moves ...

         # Return to the position that was read.
         robot.move_l(start, rd.v100, rd.fine)

Read Continuously
-----------------

A continuous read runs until it is stopped. Repeated calls to ``cRobT()`` also read the position,
but each call is a separate command. Each call takes a cycle that would otherwise send a queued
move, and blocks the calling thread.

A continuous read runs in three steps:

1. ``startCRobT()`` starts the read and returns its future. The future reaches the **Active**
   state with the first reading.
2. ``current()`` on the future returns the newest reading.
3. ``stopCRobT()`` stops the read, and returns without waiting. The future reaches the **Done**
   state with a final reading.

The following example starts a read, takes the newest reading, and stops the read:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // Start the read, and wait for the first reading.
         auto read = robot.startCRobT();
         read.wait_for_active();

         // Take the newest reading.
         const rd::RobTarget now = read.current();

         // Stop the read.
         robot.stopCRobT(read);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         # Start the read, and wait for the first reading.
         read = robot.start_c_rob_t()
         read.wait_for_active()

         # Take the newest reading.
         now = read.current()

         # Stop the read.
         robot.stop_c_rob_t(read)

.. note::

   A continuous read occupies a place in the command buffer of the controller until it stops. Stop
   a read when it is no longer needed.

.. tip::

   For the position of the flange and the joints on every control cycle, see
   :doc:`../position-stream`.
