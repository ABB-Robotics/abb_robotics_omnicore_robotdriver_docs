.. meta::
   :description: The OmniCore™ RobotDriver motion commands moveJ, moveL, moveAbsJ and moveAbsL: the
                 target each takes, how it interpolates the path, and the arguments of a move.

Motion Commands
===============

A motion command moves the robot to a target. The motion commands of OmniCore™ RobotDriver follow
the RAPID move instructions MoveJ, MoveL, MoveAbsJ and MoveAbsL.

.. note::

   RobotDriver uses SI units: positions in m, angles in rad, and orientations as scalar-first unit
   quaternions. RAPID and RobotStudio use mm and degrees, so convert values copied from them.

The Four Motion Commands
------------------------

The motion commands differ in the type of target they take, and in how they interpolate the path to
it:

.. list-table::
   :header-rows: 1
   :widths: 22 18 34 26

   * - Command
     - RAPID
     - Target
     - Interpolation
   * - ``moveJ()``
     - MoveJ
     - Pose (``RobTarget``)
     - Joint
   * - ``moveL()``
     - MoveL
     - Pose (``RobTarget``)
     - Linear
   * - ``moveAbsJ()``
     - MoveAbsJ
     - Joint positions (``JointTarget``)
     - Joint
   * - ``moveAbsL()``
     - MoveAbsL
     - Joint positions (``JointTarget``)
     - Linear

The external axes of a target are unused by default, and are then not commanded. An axis set to 0
moves to its calibration position.

The following example calls each motion command once:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // Two pose targets, 0.1 m apart in z, with the tool pointing down.
         const rd::RobTarget above{{0.5f, 0.0f, 0.3f, 0.0f, 0.0f, 1.0f, 0.0f}};
         const rd::RobTarget pick{{0.5f, 0.0f, 0.2f, 0.0f, 0.0f, 1.0f, 0.0f}};

         // Two joint targets, which differ in J1.
         const rd::JointTarget home{{0.0f, 0.0f, 0.0f, 0.0f, 1.5708f, 0.0f}};
         const rd::JointTarget ready{{0.7854f, 0.0f, 0.0f, 0.0f, 1.5708f, 0.0f}};

         // Joint interpolation to a pose, then a straight line to the next pose.
         robot.moveJ(above, rd::v500, rd::z10);
         robot.moveL(pick, rd::v100, rd::fine);

         // Joint interpolation to joint positions, then a straight line to joint positions.
         robot.moveAbsJ(home, rd::v500, rd::z10);
         robot.moveAbsL(ready, rd::v100, rd::fine);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         # Two pose targets, 0.1 m apart in z, with the tool pointing down.
         above = rd.RobTarget(rd.Pose(0.5, 0.0, 0.3, 0.0, 0.0, 1.0, 0.0))
         pick = rd.RobTarget(rd.Pose(0.5, 0.0, 0.2, 0.0, 0.0, 1.0, 0.0))

         # Two joint targets, which differ in J1.
         home = rd.JointTarget(rd.RobotJointPositions(0.0, 0.0, 0.0, 0.0, 1.5708, 0.0))
         ready = rd.JointTarget(rd.RobotJointPositions(0.7854, 0.0, 0.0, 0.0, 1.5708, 0.0))

         # Joint interpolation to a pose, then a straight line to the next pose.
         robot.move_j(above, rd.v500, rd.z10)
         robot.move_l(pick, rd.v100, rd.fine)

         # Joint interpolation to joint positions, then a straight line to joint positions.
         robot.move_abs_j(home, rd.v500, rd.z10)
         robot.move_abs_l(ready, rd.v100, rd.fine)

Interpolation
-------------

* **Joint**: All axes reach the target at the same time, and the TCP does not move in a straight
  line.
* **Linear**: The TCP moves in a straight line.

.. tip::

   Use joint interpolation to move quickly when the path does not matter, and linear interpolation
   when the path of the tool matters, for example to approach a part.

Speed, Zone, Tool and Work Object
---------------------------------

Every motion command also takes a speed, and optionally a zone, a tool and a work object:

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Argument
     - Sets
     - Default
   * - Speed
     - How fast the move runs. A negative component selects the maximum of the controller.
     - Required
   * - Zone
     - How the move ends: stops at the target, or blends into the next move.
     - ``fine``
   * - Tool
     - The tool on the robot, whose TCP moves to the target.
     - ``tool0``
   * - Work object
     - The coordinate system of the target.
     - ``wobj0``

.. note::

   A joint target does not depend on the tool or the work object. For a joint target, the tool sets
   the load, and both set the TCP speed and the corner path.

A zone blends only when the next move is available in time. See :doc:`command-execution`.
