.. meta::
   :description: How OmniCore™ RobotDriver works with the OmniCore™ controller and its EGMC option,
                 when to use each feature, and how the C++ and Python APIs compare.

Introduction
============

OmniCore™ RobotDriver lets your application stream high-level motion commands or send low-level
guidance references one control cycle at a time. The library runs on an external computer and
communicates with the OmniCore controller through RobotWare's Externally Guided Motion and
Command (EGMC) option. OPC UA carries commands, outcomes and controller state. UDP carries
guidance references and position feedback.

.. container:: workcell-overview sd-mb-4

   .. image:: ../_static/img/robotdriver-command-feedback.svg
      :alt: RobotDriver on the external workstation sends commands and guidance to EGMC on the
            OmniCore controller and receives robot feedback. The controller drives the GoFa.

Features
--------

* :doc:`Command Stream <../user-guide/command-stream/index>`: Send commands such as MoveJ and MoveL.
* :doc:`Position Guidance <../user-guide/position-guidance/index>`: Send a joint or pose reference
  each cycle.
* :doc:`Position Stream <../user-guide/position-stream>`: Receive measured robot and external-axis
  positions each cycle.
* :doc:`Online Switching <../user-guide/online-switching>`: Switch between Command Stream and
  Position Guidance.
* :doc:`Digital I/O <../user-guide/digital-io>`: Read inputs and outputs, or set outputs.

.. grid:: 1 1 2 2
   :gutter: 3
   :class-container: motion-comparison

   .. grid-item::

      .. rubric:: Command Stream

      .. image:: ../_static/img/command-stream-targets.svg
         :alt: Five numbered targets mark the ends, bends and midpoint of an S-shaped metal strip.

      Send five targets along the strip. The controller plans the motion between them.

   .. grid-item::

      .. rubric:: Position Guidance

      .. image:: ../_static/img/position-guidance-references.svg
         :alt: Red dots trace the centerline of the same strip, disappearing behind the robot.

      Follow the curve by sending a joint or pose reference each control cycle.

Use Cases
---------

* **Vision-guided picking.** Send pick targets from a camera to Command Stream.
* **Cell coordination.** Wait for a machine-ready signal before sending the next move.
* **Sensor-guided motion.** Adjust the path with Position Guidance and sensor feedback.
* **Approach and guide.** Move into place with Command Stream, then switch to Position Guidance.
* **Custom paths.** Follow your planner's path with Position Guidance.
* **Monitoring.** Display live robot positions with Position Stream.

Language Support
----------------

* **C++:** ``omnicore_robotdriver`` is the RobotDriver client library.
* **Python:** ``pyomnicore-robotdriver`` provides Python bindings for ``omnicore_robotdriver``.

See the installation guides for :doc:`C++ <installation/cpp>` and :doc:`Python
<installation/python>`.

.. _limitations:

Limitations
-----------

These EGMC limits apply to all features:

* RobotWare 8 only. See :doc:`compatibility`.
* MultiMove is not supported.
* Multi-client use is not supported.
* A robot can run :doc:`Command Stream moves or Position Guidance <../user-guide/online-switching>`,
  not both at once.
