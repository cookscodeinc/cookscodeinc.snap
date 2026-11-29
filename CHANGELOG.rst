===============================
cookscodeinc snap Release Notes
===============================

.. contents:: Topics

v1.0.0
======

Release Summary
---------------

This is the initial release of the jcook3701.snap collection. Ansible installer for snap packages.

Minor Changes
-------------

- Migrate repository ownership and documentation to Cook's Code, Inc.
- Retain the existing jcook3701.pkgs and jcook3701.utils dependencies.

Breaking Changes / Porting Guide
--------------------------------

- Use the cookscodeinc.snap namespace for new collection installations and update fully qualified role names. The legacy collection remains available.

Bugfixes
--------

- Correct Snap package manager role references in the code and htop roles.
