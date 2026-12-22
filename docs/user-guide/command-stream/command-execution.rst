.. meta::
   :description: How OmniCore™ RobotDriver runs a command: the motion queue, backpressure,
                 asynchronous moves, and how running ahead of the robot allows blending.

Command Execution
=================

Motion calls return a command future after waiting for planner admission at a blended endpoint, or
successful completion at a fine endpoint. Asynchronous motion calls return the future after local
queueing, without waiting for planner admission or completion. See :doc:`command-lifecycle`.

The external application can therefore advance ahead of robot motion, so that successive moves are
available to the controller for planning and blending. RobotDriver applies backpressure to calls
that wait for admission when too many moves are outstanding.

The Path of a Command
---------------------

When the external application sends a command, the command passes through these stages:

1. RobotDriver adds the command to one of two internal queues:

   a. Moves go into the motion queue.
   b. Path control and position reads go into the priority queue.

2. RobotDriver takes the next command from the priority queue, or from the motion queue if the
   priority queue is empty, and sends it to the controller over OPC UA.
3. The controller buffers commands it accepts and processes them according to priority and order
   of arrival.
4. The controller reports command states and whether it refused the new request.
5. RobotDriver updates the future of each command until it reaches a final state. See
   :doc:`command-lifecycle`.

In Command Stream, RobotDriver sends at most one command per cycle at a nominal rate of 100 Hz.

.. figure:: ../../_static/img/command-stream-path.svg
   :alt: Steps 1 to 5. The external application calls RobotDriver. Path control and position
         reads go into the priority queue, and moves go into the motion queue. RobotDriver sends at
         most one command per OPC UA cycle, checking the priority queue first. Accepted commands
         enter the controller buffer, which feeds the planner and motion control. The controller
         replies with command updates, and RobotDriver updates the application's futures.
   :width: 100%
   :align: center

   The path of a command from the external application to the robot.

.. note::

   Priority only changes the order in which commands are sent. It does not change how the robot
   stops, and it does not guarantee a response time. See :doc:`concurrency-and-synchronization`.

Application Ahead of Motion
---------------------------

A motion call with a blended endpoint returns before the move completes. Submitting the next move
without waiting for the current one gives the controller the lookahead it needs to blend through
the zone instead of stopping at the target.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         // Blended moves return after admission. The fine move waits for successful completion.
         robot.moveL(p1, rd::v500, rd::z10);
         robot.moveL(p2, rd::v500, rd::z10);
         robot.moveL(p3, rd::v500, rd::fine);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # Blended moves return after admission. The fine move waits for successful completion.
         robot.move_l(p1, rd.v500, rd.z10)
         robot.move_l(p2, rd.v500, rd.z10)
         robot.move_l(p3, rd.v500, rd.fine)

**Backpressure** limits how many moves can be outstanding. A move is outstanding while it is queued
or has been sent but has not yet reached a final state. In both C++ and Python, a blended move
submitted with ``moveL()`` or ``move_l()`` waits for room in the queue, while a ``fine`` move
submitted with those methods waits for successful completion. See
:doc:`concurrency-and-synchronization` for details on which calls block and when they return.

An asynchronous move returns a future immediately. In C++, ``get()`` waits for the outcome and
throws when the command fails or is cleared. In Python, ``result()`` has the same contract. While
``clearPath()`` runs, a motion call waits for it to return before it queues the move. From
``stopMove()`` until ``startMove()`` completes, a blocking motion call waits before it queues the
move.

If the application waits after every move, the next move is not submitted before the current move
completes, and the path planner has no lookahead. The robot can then stop at each target, even when
a zone such as ``z10`` is specified.

.. tip::

   Use ``fine`` where the next statement depends on reaching the target. Do not call ``get()`` or
   ``result()`` on a blended move before submitting its continuation; doing so removes the planner
   lookahead needed for blending.

Asynchronous Commands
---------------------

Each motion command has an asynchronous variant, such as ``asyncMoveL()`` (``async_move_l()`` in
Python). It returns a future without waiting for queue capacity or completion, even for a ``fine``
endpoint. It joins the same motion queue behind already queued moves and counts as outstanding.

.. note::

   RobotDriver does not limit asynchronous moves, but the controller's command buffer has a limited
   size. Retain and check the future of each move.

For a complete program, see the :doc:`Asynchronous Moves example
<../../examples/basic-motion/asynchronous-moves>`. For moves submitted from several threads, see
:doc:`concurrency-and-synchronization`.
