.. meta::
   :description: Safety and security with OmniCore™ RobotDriver: the safety of personnel, testing
                 and validation, the safety regulations to follow, and network security.

Safety and Security
===================

The following guidance is from the *Application manual - Externally Guided Motion & Command*
(:abbdoc:`3HAC102758-001`) and applies to the EGMC option.

Safety of Personnel
-------------------

A robot is heavy and extremely powerful regardless of its speed. A pause or long stop in movement
can be followed by a fast hazardous movement. Even if a pattern of movement is predicted, a change
in operation can be triggered by an external signal resulting in an unexpected movement.

Therefore, it is important that all safety regulations are followed when entering safeguarded
space.

.. warning::

   Program changes should always be validated and tested before entering production, to protect
   humans and property. Ensure it is possible to stop the robot with a protective stop device.

.. warning::

   The end-user is responsible for motion from the external client after the RAPID instruction,
   ``EGMCActivate``, is executed.

Validation
----------

Applications using this option must be thoroughly tested in simulation before deployment.
Simulation does not replace application-specific risk assessment, verification of
safety functions, or controlled commissioning and validation on the actual robot installation.

EGMC commands, position feedback and communication timeouts must not be relied upon as safety
functions. Appropriate safety-rated protective measures must remain effective independently of the
external client and its communication with the controller.

Safety Regulations
------------------

Before beginning work with the robot, make sure you are familiar with the safety regulations
described in the manual *Safety manual for robot - Manipulator and IRC5 or OmniCore controller*
(:abbdoc:`3HAC031045-001`).

Network Security
----------------

This product is designed to be connected to and to communicate information and data via a network
interface. It is your sole responsibility to provide, and continuously ensure, a secure connection
between the product and to your network or any other network (as the case may be). You shall
establish and maintain any appropriate measures (such as, but not limited to, the installation of
firewalls, application of authentication measures, encryption of data, installation of anti-virus
programs, etc) to protect the product, the network, its system and the interface against any kind
of security breaches, unauthorized access, interference, intrusion, leakage and/or theft of data or
information. ABB Ltd and its entities are not liable for damage and/or loss related to such security
breaches, any unauthorized access, interference, intrusion, leakage and/or theft of data or
information.

.. seealso::

   For more information, see the section Cyber security in *Operating manual - Integrator's guide
   OmniCore* (:abbdoc:`3HAC065037-001`).
