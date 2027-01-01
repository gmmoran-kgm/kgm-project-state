# Glossary

Terms used in more than one project, defined once.  A term used in only one project
belongs in that project's file, under "Terms used only in this project."

A glossary states what a term means.  It does not carry current values.  A rated
power, a design solidity, or any other figure lives in the project file or the
repository that owns it, where it is maintained and where its source is recorded.

Updated: 2027-01-01

## AEP

Annual energy production.

## Agent skill

A folder holding a `SKILL.md` file, which a coding agent loads as instructions when
the work matches that file's description.  A skill supplies instructions only.  It
does not change the model.  Claude Code, Codex, Cursor, and several other agents
read the same format.

## BESS

Battery energy storage system.

## COD

Commercial operation date.

## DER

Distributed energy resource.  Wind, solar photovoltaic, battery storage, and
generator sets are each a distributed energy resource.

## DMST

Double multiple stream tube.  A method for computing the aerodynamic performance of
a vertical axis wind turbine rotor.

## EoR

Engineer of record.

## EPC

Engineering, procurement, and construction.

## ERCOT

Electric Reliability Council of Texas.  The independent system operator for most of
the Texas electrical grid.

## FEOC

Foreign entity of concern.  A tax credit eligibility restriction.

## Grid-following

A resource that cannot create its own local electrical grid, and can produce
electricity only while connected to the local utility grid.  See Grid-forming.

## Grid-forming

A resource that can create its own local electrical grid without needing to be
connected to the local utility grid.  See Grid-following.

Which resources are grid-forming is a property of a particular system, not of the
term, and is recorded per project.

## GWC

Generalized wind climate.  The Global Wind Atlas wind product, supplied as a `.lib`
file carrying roughness classes, heights, and direction sectors.

## HE4.5

Hover Energy's turbine: a three-bladed H-rotor vertical axis wind turbine.
Performance figures are held in the performance workbook and are not repeated here.

## HVCB

High voltage circuit breaker.

## ITC

Investment tax credit.

## KGM

KGM Consultants, LLC.  Garrett Moran's own engineering and consulting practice.

## Lane

One of the consulting board's project columns, each carrying an id such as
`aevit-modal` and a display name such as "Aevit · Modal Power O&M".

## MCP

Model Context Protocol.  The interface through which an agent reaches a tool or data
source running outside it, such as a connected application or a local server.

## MMS

Microgrid Management System.  The supervisory, secondary control layer of a
microgrid.

## MPT

Main power transformer.

## MW-AC

Megawatt, alternating current.

## MW-DC

Megawatt, direct current.

## O&M

Operations and maintenance.

## OPGW

Optical ground wire.  Overhead shield wire carrying optical fibers.

## PCC

Point of common coupling.  The point at which a microgrid meets the local utility
grid.

## PCIe

Peripheral Component Interconnect Express.  The expansion slot standard by which a
desktop computer accepts a card such as a graphics card.  Whether a particular
machine has a free slot is recorded in the project file that owns that machine.

## SGIA

Standard generator interconnection agreement.

## SKILL.md

The markdown file at the root of an agent skill.  It carries the skill's name, the
description that decides when the skill is used, and the instructions themselves.

## Solidity

N\*c/R: blade count multiplied by chord, divided by radius.

N\*c/(2\*pi\*R) is circumference coverage, and is never called solidity.  The two are
confused easily, and a figure quoted without its basis cannot be checked.

## TSR

Tip speed ratio.

## VAWT

Vertical axis wind turbine.

## X2D

Bambu Lab X2D, Garrett's 3D printer.
