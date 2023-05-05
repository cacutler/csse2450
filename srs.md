# Software Requirements Specification for <Project>

Version 1.0 approved

Prepared by <author>
<date created>

## Revision History

- Alex Cutler, 2/14/2023, Writing out the Purpose, 1.1
- Alex Cutler, 2/16/2023, Completing the rest of the Introduction Portion, 1.2-1.5
- Kaden Hastings, 2/21/2023 Completed all of Section 2

## 1. Introduction

### 1.1 Purpose

This product is intended to connect citizens of the wizarding world, mainly witches and wizards, with those of the regular world.  

### 1.2 Document Conventions

We will be using standard fonts and highlighting in this document.

### 1.3 Intended Audience and Reading Suggestions

This document is intended for users, testers(students), developers(students), and project managers(professors).
This SRS will contain project requirements as well as what features we will implement as well as how we implemented them.  

### 1.4 Product Scope

This product is a social network software product meant to be used by both wizard and regular citizens to connect them with each other.  
It is also meant to provide spell guides, magical creature guides, and help guides to the product's users.

### 1.5 References

We won't be using any outside references for this project.

## 2. Overall Description

### 2.1 Product Perspective

This is a self-contained product

### 2.2 Product Functions

Help Guide
Spell Guide
Magical Creature Guide
View Profiles

### 2.3 User Classes and Characteristics

Important People:
    -Wizards/Witches
    -Fanboys/girls
Non-Important People:
    -Muggles
    -Death Eaters

### 2.4 Operating Environment

The product will be available for current versions of mac/windows

### 2.5 Design and Implementation Constraints

Security issues might limit our options in providing a good space for all

### 2.6 User Documentation

The software will provide a Help Guide to help the users if they get stuck and are unaware of what they are able to do on the site

### 2.7 Assumptions and Dependencies

Some factors that might affects the reuqirements would be bugs or areas where we were not clear enough in our requirements or purposes


## 3. External Interface Requirements

### 3.1 User Interfaces

<Describe the logical characteristics of each interface between the software
product and the users. This may include sample screen images, any GUI standards
or product family style guides that are to be followed, screen layout
constraints, standard buttons and functions (e.g., help) that will appear on
every screen, keyboard shortcuts, error message display standards, and so on.
Define the software components for which a user interface is needed. Details of
the user interface design should be documented in a separate user interface
specification.>

### 3.2 Hardware Interfaces

<Describe the logical and physical characteristics of each interface between the
software product and the hardware components of the system. This may include the
supported device types, the nature of the data and control interactions between
the software and the hardware, and communication protocols to be used.>

### 3.3 Software Interfaces

<Describe the connections between this product and other specific software
components (name and version), including databases, operating systems, tools,
libraries, and integrated commercial components. Identify the data items or
messages coming into the system and going out and describe the purpose of each.
Describe the services needed and the nature of communications. Refer to
documents that describe detailed application programming interface protocols.
Identify data that will be shared across software components. If the data
sharing mechanism must be implemented in a specific way (for example, use of a
global data area in a multitasking operating system), specify this as an
implementation constraint.>

### 3.4 Communications Interfaces

<Describe the requirements associated with any communications functions required
by this product, including e-mail, web browser, network server communications
protocols, electronic forms, and so on. Define any pertinent message formatting.
Identify any communication standards that will be used, such as FTP or HTTP.
Specify any communication security or encryption issues, data transfer rates,
and synchronization mechanism.>

## 4. System Features

<This template illustrates organizing the functional requirements for the
product by system features, the major services provided by the product. You may
prefer to organize this section by use case, mode of operation, user class,
object class, functional hierarchy, or combinations of these, whatever makes the
most logical sense for your product.>

<You may modify the structure of this secture according to the software process
you are using for this project. For example, if you are using agile (or some of
its derivations) and you need to format the features in terms of user stories,
you may replace the format below with your own adaptation for each user story.>

### 4.1 View Profile

### 4.1.1 Description and Priority

High Priority - Allow users to search and interact with other users profile. Highly beneficial for website and necessary nowadays for users.

### 4.1.2 Stimulus/Response Sequences

<List the sequences of user actions and system responses that stimulate the
behavior defined for this feature. These will correspond to the dialog elements
associated with use cases.>
Having a pushable profile tab that will allow users to view their profile. On this page they can view
how many people they follow and who follows them. Their posts and likes can be set to either public or private and have the option to set each indiviually.

### 4.1.3 Functional Requirements

<Itemize the detailed functional requirements associated with this feature.
These are the software capabilities that must be present in order for the user
to carry out the services provided by the feature, or to execute the use case.
Include how the product should respond to anticipated error conditions or
invalid inputs. Requirements should be concise, complete, unambiguous,
verifiable, and necessary. Use "TBD" as a placeholder to indicate when necessary
information is not yet available.>
Needs to be able to gather and display followers and following into a presentable list. Effectively dislpay the user's post on his profile so that it displays appropriately and does not have awkward space. Allows for the options to follow and send a message to the owner of the profile.

<Each requirement should be uniquely identified with a sequence number or a
meaningful tag of some kind.>

- REQ-1: Messaging system.
- REQ-2: Incoming friend request

### 4.2 Add User

### 4.2.1 Description and Priority

High Priority - Allows users to add other users on their social media account.

### 4.2.2 Stimulus/Response Sequences

### 4.2.3 Functional Requirements

- REQ-1: Search bar
- REQ-2: Friend Request button

### 4.3 Spell Guide

### 4.3.1 Description and Priority

### 4.3.2 Stimulus/Response Sequences

### 4.3.3 Functional Requirements

### 4.4 Magical Creature Guide

### 4.4.1 Description and Priority

### 4.4.2 Stimulus/Response Sequences

### 4.4.3 Functional Requirements

### 4.5 Help Guide

### 4.5.1 Description and Priority

### 4.5.2 Stimulus/Response Sequences

### 4.5.3 Functional Requirements

### 4.6 Night/Dark Mode Support (Could be implemented if we choose)?

### 4.6.1 Description and Priority

### 4.6.2 Stimulus/Response Sequences

### 4.6.3 Functional Requirements

### 4.7 Translation Implementation (Could be implemented if we choose)?

### 4.7.1 Description and Priority

### 4.7.2 Stimulus/Response Sequences

### 4.7.3 Functional Requirements

### 4.8 Add Spells (Could be implemented if we choose)?

### 4.8.1 Description and Priority

### 4.8.2 Stimulus/Response Sequences

### 4.8.3 Functional Requirements

### 4.9 Add Magical Creatures (Could be implemented if we choose)?

### 4.9.1 Description and Priority

### 4.9.2 Stimulus/Response Sequences

### 4.9.3 Functional Requirements

## 5. Other Nonfunctional Requirements

### 5.1 Performance Requirements

There aren't any specific performance requirements.

### 5.2 Safety Requirements

We advise users to use all spells and other magic guides as intended.  All guides and information within are for learning purposes.

### 5.3 Security Requirements

Require users to create a unique username and password to access their account.

### 5.4 Software Quality Attributes

The platform should be designed to work seamlessly across different devices and operating systems to ensure that users can access the platform from wherever they are, on whatever device they prefer.  The platform should be designed with clean, modular code and well-documented features to make it easy for developers to maintain and extend the system over time.

### 5.5 Business Rules

Only witches and wizards are authorized to use magic.  All guides and information within are for learning purposes.

## 6. Other Requirements

<Define any other requirements not covered elsewhere in the SRS. This might
include database requirements, internationalization requirements, legal
requirements, reuse objectives for the project, and so on. Add any new sections
that are pertinent to the project.>

## Appendix A: Glossary

<Define all the terms necessary to properly interpret the SRS, including
acronyms and abbreviations. You may wish to build a separate glossary that spans
multiple projects or the entire organization, and just include terms specific to
a single project in each SRS.>

## Appendix B: Analysis Models

<Optionally, include any pertinent analysis models, such as data flow diagrams,
class diagrams, state-transition diagrams, or entity-relationship diagrams.>

## Appendix C: To Be Determined List

<Collect a numbered list of the TBD (to be determined) references that remain in
the SRS so they can be tracked to closure.>
