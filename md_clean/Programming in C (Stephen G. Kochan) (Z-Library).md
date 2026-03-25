# Programming in C

# Programming in C

**Fourth Edition**

**Stephen G. Kochan**

Upper Saddle River, NJ • Boston • Indianapolis • San Francisco

New York • Toronto • Montreal • London • Munich • Paris • Madrid

Cape Town • Sydney • Tokyo • Singapore • Mexico City

**Programming in C, Fourth Edition**

transmitted by any means, electronic, mechanical, photocopying, recording, or otherwise, without

written permission from the publisher. No patent liability is assumed with respect to the use of the

information contained herein. Although every precaution has been taken in the preparation of this

book, the publisher and author assume no responsibility for errors or omissions. Nor is any liability

assumed for damages resulting from the use of the information contained herein.

First Printing: August 2014

**Acquisitions Editor**

Mark Taber

**Managing Editor**

Sandra Schroeder

**Project Editor**

Mandie Frank

**Copy Editor**

Charlotte Kughen

**Indexer**

Brad Herriman

**Proofreader**

Debbie Williams

**Technical Editor**

Siddhartha Singh

**Editorial Assistant**

Vanessa Evans

**Designer**

Chuti Prasertsith

**Compositor**

Mary Sudul

**Trademarks**

All terms mentioned in this book that are known to be trademarks or service marks have been

appropriately capitalized. The publisher cannot attest to the accuracy of this information. Use of a

term in this book should not be regarded as affecting the validity of any trademark or service mark.

**Warning and Disclaimer**

Every effort has been made to make this book as complete and as accurate as possible, but no

warranty or fitness is implied. The information provided is on an “as is” basis. The author and the

publisher shall have neither liability nor responsibility to any person or entity with respect to any loss

or damages arising from the information contained in this book.

**Special Sales**

For information about buying this title in bulk quantities, or for special sales opportunities (which

may include electronic versions; custom cover designs; and content particular to your business,

training goals, marketing focus, or branding interests), please contact our corporate sales department

at corpsales@pearsoned.com or (800) 382-3419.

For government sales inquiries, please contact governmentsales@pearsoned.com.

For questions about sales outside the U.S., please contact international@pearsoned.com.

## Developer’s Library

## ESSENTIAL REFERENCES FOR PROGRAMMING

## PROFESSIONALS

_Developer’s Library_ books are designed to provide practicing programmers with unique, high-quality

references and tutorials on the programming languages and technologies they use in their daily work.

All books in the _Developer’s Library_ are written by expert technology practitioners who are

especially skilled at organizing and presenting information in a way that’s useful for other

programmers.

Key titles include some of the best, most widely acclaimed books within their topic areas:

_Programming in Objective-C_

Stephen G. Kochan

_MySQL_

Paul DuBois

_Linux Kernel Development_

Robert Love

_Python Essential Reference_

David Beazley

_PostgreSQL_

Korry Douglas

_C++ Primer Plus_

Stephen Prata

Developer’s Library books are available in print and in electronic formats at most retail and online

bookstores, as well as by subscription from Safari Books Online at **safari.informit.com**

**Developer’s Library**

informit.com/devlibrary

_For my mother and father_

## Contents at a Glance

**Introduction**

**1 Some Fundamentals**

**2 Compiling and Running Your First Program**

**3 Variables, Data Types, and Arithmetic Expressions**

**4 Program Looping**

**5 Making Decisions**

**6 Working with Arrays**

**7 Working with Functions**

**8 Working with Structures**

**9 Character Strings**

**10 Pointers**

**11 Operations on Bits**

**12 The Preprocessor**

**13 Extending Data Types with the Enumerated Data Type, Type Definitions, and Data Type**

**Conversions**

**14 Working with Larger Programs**

**15 Input and Output Operations in C**

**16 Miscellaneous and Advanced Features**

**17 Debugging Programs**

**18 Object-Oriented Programming**

**A C Language Summary**

**B The Standard C Library**

**C Compiling Programs with gcc**

**D Common Programming Mistakes**

**E Resources**

**Index**

## Table of Contents

**Introduction**

**1 Some Fundamentals**

Programming

Higher-Level Languages

Operating Systems

Compiling Programs

Integrated Development Environments

Language Interpreters

**2 Compiling and Running Your First Program**

Compiling Your Program

Running Your Program

Understanding Your First Program

Displaying the Values of Variables

Comments

Exercises

**3 Variables, Data Types, and Arithmetic Expressions**

Understanding Data Types and Constants

The Integer Type

The Floating Number Type

The Extended Precision Type

The Single Character Type

The Boolean Data Type

Type Specifiers:

,

,

,

, and

Working with Variables

Working with Arithmetic Expressions

Integer Arithmetic and the Unary Minus Operator

Combining Operations with Assignment: The Assignment Operators

Types

 and

Exercises

**4 Program Looping**

Triangular Numbers

The

 Statement

Relational Operators

Aligning Output

Program Input

Nested

 Loops

 Loop Variants

The

 Statement

The

 Statement

The

 Statement

The

 Statement

Exercises

**5 Making Decisions**

The

 Statement

The

 Construct

Compound Relational Tests

Nested

 Statements

The

 Construct

The

 Statement

Boolean Variables

The Conditional Operator

Exercises

**6 Working with Arrays**

Defining an Array

Using Array Elements as Counters

Generating Fibonacci Numbers

Using an Array to Generate Prime Numbers

Initializing Arrays

Character Arrays

Base Conversion Using Arrays

The

 Qualifier

Multidimensional Arrays

Variable Length Arrays

Exercises

**7 Working with Functions**

Defining a Function

Arguments and Local Variables

Function Prototype Declaration

Automatic Local Variables

Returning Function Results

Functions Calling Functions Calling...

Declaring Return Types and Argument Types

Checking Function Arguments

Top-Down Programming

Functions and Arrays

Assignment Operators

Sorting Arrays

Multidimensional Arrays

Global Variables

Automatic and Static Variables

Recursive Functions

Exercises

**8 Working with Structures**

The Basics of Structures

A Structure for Storing the Date

Using Structures in Expressions

Functions and Structures

A Structure for Storing the Time

Initializing Structures

Compound Literals

Arrays of Structures

Structures Containing Structures

Structures Containing Arrays

Structure Variants

Exercises

**9 Character Strings**

Revisiting the Basics of Strings

Arrays of Characters

Variable-Length Character Strings

Initializing and Displaying Character Strings

Testing Two Character Strings for Equality

Inputting Character Strings

Single-Character Input

The Null String

Escape Characters

More on Constant Strings

Character Strings, Structures, and Arrays

A Better Search Method

Character Operations

Exercises

**10 Pointers**

Pointers and Indirection

Defining a Pointer Variable

Using Pointers in Expressions

Working with Pointers and Structures

Structures Containing Pointers

Linked Lists

The Keyword

 and Pointers

Pointers and Functions

Pointers and Arrays

A Slight Digression About Program Optimization

Is It an Array or Is It a Pointer?

Pointers to Character Strings

Constant Character Strings and Pointers

The Increment and Decrement Operators Revisited

Operations on Pointers

Pointers to Functions

Pointers and Memory Addresses

Exercises

**11 Operations on Bits**

The Basics of Bits

Bit Operators

The Bitwise AND Operator

The Bitwise Inclusive-OR Operator

The Bitwise Exclusive-OR Operator

The Ones Complement Operator

The Left Shift Operator

The Right Shift Operator

A Shift Function

Rotating Bits

Bit Fields

Exercises

**12 The Preprocessor**

The

 Statement

Program Extendability

Program Portability

More Advanced Types of Definitions

The  Operator

The

 Operator

The

 Statement

System Include Files

Conditional Compilation

The

,

,

, and

 Statements

The

 and

 Preprocessor Statements

The

 Statement

Exercises

**13 Extending Data Types with the Enumerated Data Type, Type Definitions, and Data Type**

**Conversions**

Enumerated Data Types

The

 Statement

Data Type Conversions

Sign Extension

Argument Conversion

Exercises

**14 Working with Larger Programs**

Dividing Your Program into Multiple Files

Compiling Multiple Source Files from the Command Line

Communication Between Modules

External Variables

 Versus

 Variables and Functions

Using Header Files Effectively

Other Utilities for Working with Larger Programs

The

 Utility

The

 Utility

Unix Utilities:

,

,

, and so on

**15 Input and Output Operations in C**

Character I/O:

 and

Formatted I/O:

 and

The

 Function

The

 Function

Input and Output Operations with Files

Redirecting I/O to a File

End of File

Special Functions for Working with Files

The

 Function

The

 and

 Functions

The

 Function

The

 Function

The

 and

 Functions

The

 and

 Functions

,

, and

The

 Function

Renaming and Removing Files

Exercises

**16 Miscellaneous and Advanced Features**

Miscellaneous Language Statements

The

 Statement

The null Statement

Working with Unions

The Comma Operator

Type Qualifiers

The

 Qualifier

The

 Qualifier

The

 Qualifier

Command-line Arguments

Dynamic Memory Allocation

The

 and

 Functions

The

 Operator

The

 Function

Exercises

**17 Debugging Programs**

Debugging with the Preprocessor

Debugging Programs with

Working with Variables

Source File Display

Controlling Program Execution

Getting a Stack Trace

Calling Functions and Setting Arrays and Structures

Getting Help with

 Commands

Odds and Ends

**18 Object-Oriented Programming**

What Is an Object Anyway?

Instances and Methods

Writing a C Program to Work with Fractions

Defining an Objective-C Class to Work with Fractions

Defining a C++ Class to Work with Fractions

Defining a C# Class to Work with Fractions

**A C Language Summary**

1.0 Digraphs and Identifiers

2.0 Comments

3.0 Constants

4.0 Data Types and Declarations

5.0 Expressions

6.0 Storage Classes and Scope

7.0 Functions

8.0 Statements

9.0 The Preprocessor

**B The Standard C Library**

Standard Header Files

String Functions

Memory Functions

Character Functions

I/O Functions

In-Memory Format Conversion Functions

String-to-Number Conversion

Dynamic Memory Allocation Functions

Math Functions

General Utility Functions

**C Compiling Programs with gcc**

General Command Format

Command-Line Options

**D Common Programming Mistakes**

**E Resources**

The C Programming Language

C Compilers and Integrated Development Environments

Miscellaneous

**Index**

## About the Author

**Stephen G. Kochan** has been developing software with the C programming language for more than

30 years. He is the author of several best-selling titles on the C language, including _Programming in_

_C_, _Programming in Objective-C_, and _Topics in C Programming_. He has also written extensively on

Unix and is the author or coauthor of _Exploring the Unix System_ and _Unix Shell Programming_.

**Contributing Author, Fourth Edition**

**Dean Miller** is a writer and editor with more than 20 years of experience in both the publishing and

licensed consumer products businesses. He is coauthor of the most recent editions of _Sams Teach_

_Yourself C in One Hour a Day,_ and _Sams Teach Yourself Beginning Programming in 24 Hours_.

## Acknowledgments

I wish to thank the following people for their help in the preparation of various versions of this text:

Douglas McCormick, Jim Scharf, Henry Tabickman, Dick Fritz, Steve Levy, Tony Ianinno, and Ken

Brown. I also want to thank Henry Mullish of New York University for teaching me so much about

writing and for getting me started in the publishing business.

At Pearson, I’d like to thank Mark Taber and my project editor Mandie Frank. Thanks also to my copy

editor, Charlotte Kughen, and my technical editor, Siddhartha Singh. Finally, I’d like to thank all the

other people from Pearson who were involved on this project, even if I did not work with them

directly.

## We Want to Hear from You!

As the reader of this book, _you_ are our most important critic and commentator. We value your opinion

and want to know what we’re doing right, what we could do better, what areas you’d like to see us

publish in, and any other words of wisdom you’re willing to pass our way.

We welcome your comments. You can email or write directly to let us know what you did or didn’t

like about this book—as well as what we can do to make our books better.

_Please note that we cannot help you with technical problems related to the topic of this book, and_

_that due to the high volume of mail we receive, we might not be able to reply to every message._

When you write, please be sure to include this book’s title and author, as well as your name and

phone number or email address.

Email:   feedback@developers-library.info

Mail:     Reader Feedback

               Addison-Wesley Developer’s Library

               800 East 96th Street

               Indianapolis, IN 46240 USA

## Reader Services

Visit our website and register this book at www.informit.com/register for convenient access to any

updates, downloads, or errata that might be available for this book.

## Introduction

The C programming language was pioneered by Dennis Ritchie at AT&T Bell Laboratories in the

early 1970s. It was not until the late 1970s, however, that this programming language began to gain

widespread popularity and support. This was because until that time C compilers were not readily

available for commercial use outside of Bell Laboratories. Initially, C’s growth in popularity was

also spurred on in part by the equal, if not faster, growth in popularity of the Unix operating system.

This operating system, which was also developed at Bell Laboratories, had C as its “standard”

programming language. In fact, well over 90% of the operating system itself was written in the C

language!

The enormous success of the IBM PC and its look-alikes soon made MS-DOS the most popular

environment for the C language. As C grew in popularity across different operating systems, more and

more vendors hopped on the bandwagon and started marketing their own C compilers. For the most

part, their version of the C language was based on an appendix found in the first C programming text

—_The C Programming Language_—by Brian Kernighan and Dennis Ritchie. Unfortunately, this

appendix did not provide a complete and unambiguous definition of C, meaning that vendors were left

to interpret some aspects of the language on their own.

In the early 1980s, a need was seen to standardize the definition of the C language. The American

National Standards Institute (ANSI) is the organization that handles such things, so in 1983 an ANSI

C committee (called X3J11) was formed to standardize C. In 1989, the committee’s work was

ratified, and in 1990, the first official ANSI standard definition of C was published.

Because C is used around the world, the International Standard Organization (ISO) soon got involved.

They adopted the standard, where it was called ISO/IEC 9899:1990. Since that time, additional

changes have been made to the C language. The most recent standard was adopted in 2011. It is

known as ANSI C11, or ISO/IEC 9899:2011. It is this version of the language upon which this book is

based.

C is a “higher-level language,” yet it provides capabilities that enable the user to “get in close” with

the hardware and deal with the computer on a much lower level. This is because, although C is a

general-purpose structured programming language, it was originally designed with systems

programming applications in mind and, as such, provides the user with an enormous amount of power

and flexibility.

This book proposes to teach you how to program in C. It assumes no previous exposure to the

language and was designed to appeal to novice and experienced programmers alike. If you have

previous programming experience, you will find that C has a unique way of doing things that probably

differs from other languages you have used.

Every feature of the C language is treated in this text. As each new feature is presented, a small

_complete_ program example is usually provided to illustrate the feature. This reflects the overriding

philosophy that has been used in writing this book: to teach by example. Just as a picture is worth a

thousand words, so is a properly chosen program example. If you have access to a computer that

supports the C programming language, you are strongly encouraged to download and run each

program presented in this book and to compare the results obtained on your system to those shown in

the text. By doing so, not only will you learn the language and its syntax, but you will also become

familiar with the process of typing in, compiling, and running C programs.

You will find that program readability has been stressed throughout the book. This is because I

strongly believe that programs should be written so that they can be easily read—either by the author

or by somebody else. Through experience and common sense, you will find that such programs are

almost always easier to write, debug, and modify. Furthermore, developing programs that are

readable is a natural result of a true adherence to a structured programming discipline.

Because this book was written as a tutorial, the material covered in each chapter is based on

previously presented material. Therefore, maximum benefit will be derived from this book by reading

each chapter in succession, and you are highly discouraged from “skipping around.” You should also

work through the exercises that are presented at the end of each chapter before proceeding on to the

next chapter.

Chapter 1, “Some Fundamentals,” which covers some fundamental terminology about higher-level

programming languages and the process of compiling programs, has been included to ensure that you

understand the language used throughout the remainder of the text. From Chapter 2, “Compiling and

Running Your First Program,” on, you will be slowly introduced to the C language. By the time

Chapter 15, “Input and Output Operations in C,” rolls around, all the essential features of the language

will have been covered. Chapter 15 goes into more depth about I/O operations in C. Chapter 16,

“Miscellaneous and Advanced Features,” includes those features of the language that are of a more

advanced or esoteric nature.

Chapter 17, “Debugging Programs,” shows how you can use the C preprocessor to help debug your

programs. It also introduces you to interactive debugging. The popular debugger

 was chosen to

illustrate this debugging technique.

Over the last decade, the programming world has been abuzz with the notion of object-oriented

programming, or OOP for short. C is not an OOP language; however, several other programming

languages that are based on C are OOP languages. Chapter 18, “Object-oriented Programming,” gives

a brief introduction to OOP and some of its terminology. It also gives a brief overview of three OOP

languages that are based on C, namely C++, C#, and Objective-C.

Appendix A, “C Language Summary,” provides a complete summary of the language and is provided

for reference purposes.

Appendix B, “The Standard C Library,” provides a summary of many of the standard library routines

that you will find on all systems that support C.

Appendix C, “Compiling Programs with

,” summarizes many of the commonly used options when

compiling programs with GNU’s C compiler

.

In Appendix D, “Common Programming Mistakes,” you’ll find a list of common programming

mistakes.

Finally, Appendix E, “Resources,” provides a list of resources you can turn to for more information

about the C language and to further your studies.

This book makes no assumptions about a particular computer system or operating system on which the

C language is implemented. The text makes brief mention of how to compile and execute programs

using the popular GNU C compiler

.

## 1. Some Fundamentals

This chapter describes some fundamental terms that you must understand before you can learn how to

program in C. A general overview of the nature of programming in a higher-level language is

provided, as is a discussion of the process of compiling a program developed in such a language.

**Programming**

Computers are really very dumb machines indeed because they do only what they are told to do. Most

computer systems perform their operations on a very primitive level. For example, most computers

know how to add one to a number or how to test whether a number is equal to zero. The

sophistication of these basic operations usually does not go much further than that. The basic

operations of a computer system form what is known as the computer’s _instruction set_.

To solve a problem using a computer, you must express the solution to the problem in terms of the

instructions of the particular computer. A computer _program_ is just a collection of the instructions

necessary to solve a specific problem. The approach or method that is used to solve the problem is

known as an _algorithm_. For example, if you want to develop a program that tests if a number is odd

or even, the set of statements that solves the problem becomes the program. The method that is used to

test if the number is even or odd is the algorithm. Normally, to develop a program to solve a

particular problem, you first express the solution to the problem in terms of an algorithm and then

develop a program that implements that algorithm. So, the algorithm for solving the even/odd problem

might be expressed as follows: First, divide the number by two. If the remainder of the division is

zero, the number is even; otherwise, the number is odd. With the algorithm in hand, you can then

proceed to write the instructions necessary to implement the algorithm on a particular computer

system. These instructions would be expressed in the statements of a particular computer language,

such as Java, C++, Objective-C, or C.

**Higher-Level Languages**

When computers were first developed, the only way they could be programmed was in terms of

binary numbers that corresponded directly to specific machine instructions and locations in the

computer’s memory. The next technological software advance occurred in the development of

_assembly languages_, which enabled the programmer to work with the machine on a slightly higher

level. Instead of having to specify sequences of binary numbers to carry out particular tasks, the

assembly language permits the programmer to use symbolic names to perform various operations and

to refer to specific memory locations. A special program, known as an _assembler_, translates the

assembly language program from its symbolic format into the specific machine instructions of the

computer system.

Because a one-to-one correspondence still exists between each assembly language statement and a

specific machine instruction, assembly languages are regarded as low-level languages. The

programmer must still learn the instruction set of the particular computer system to write a program in

assembly language, and the resulting program is not _portable_; that is, the program will not run on a

different processor type without being rewritten. This is because different processor types have

different instruction sets, and because assembly language programs are written in terms of these

instruction sets, they are machine dependent.

Then, along came the so-called higher-level languages, of which the FORTRAN (FORmula

TRANslation) language was one of the first. Programmers developing programs in FORTRAN no

longer had to concern themselves with the architecture of the particular computer, and operations

performed in FORTRAN were of a much more sophisticated or higher level, far removed from the

instruction set of the particular machine. One FORTRAN instruction or _statement_ resulted in many

different machine instructions being executed, unlike the one-to-one correspondence found between

assembly language statements and machine instructions.

Standardization of the syntax of a higher-level language meant that a program could be written in the

language to be machine independent. That is, a program could run on any machine that supported the

language with few or no changes.

To support a higher-level language, a special computer program must be developed that translates the

statements of the program developed in the higher-level language into a form that the computer can

understand—in other words, into the particular instructions of the computer. Such a program is known

as a _compiler_.

**Operating Systems**

Before continuing with compilers, it is worthwhile to understand the role that is played by a computer

program known as an _operating system_.

An operating system is a program that controls the entire operation of a computer system. All input

and output (that is, I/O) operations that are performed on a computer system are channeled through the

operating system. The operating system must also manage the computer system’s resources and must

handle the execution of programs.

One of the most popular operating systems today is the Unix operating system, which was developed

at Bell Laboratories. Unix is a rather unique operating system in that it can be found on many different

types of computer systems, and under different “flavors,” such as Linux or Mac OS X. Historically,

operating systems were typically associated with only one type of computer system. But because Unix

was written primarily in the C language and made very few assumptions about the architecture of the

computer, it has been successfully ported to many different computer systems with a relatively small

amount of effort.

Microsoft Windows is another example of a popular operating system. That system is found running

primarily on Intel (or Intel-compatible) processors.

Of more recent vintage are operating systems that were developed to run on portable devices such as

cell phones and tablets. Apple’s iOS and Google’s Android operating systems are the two most

popular examples.

**Compiling Programs**

A compiler is a software program that is, in principle, no different than the ones you will see in this

book, although it is certainly much more complex. A compiler analyzes a program developed in a

particular computer language and then translates it into a form that is suitable for execution on your

particular computer system.

Figure 1.1 shows the steps that are involved in entering, compiling, and executing a computer

program developed in the C programming language and the typical Unix commands that would be

entered from the command line.

Figure 1.1 Typical steps for entering, compiling, and executing C programs from the command line.

The program that is to be compiled is first typed into a _file_ on the computer system. Computer

installations have various conventions that are used for naming files, but in general, the choice of the

name is up to you. C programs can typically be given any name provided the last two characters are

“.c” (this is not so much a requirement as it is a convention). So, the name

 might be a valid

filename for a C program on your system.

A text editor is usually used to enter the C program into a file. For example,

 is a popular text

editor used on Unix systems. The program that is entered into the file is known as the _source program_

because it represents the original form of the program expressed in the C language. After the source

program has been entered into a file, you can then proceed to have it compiled.

The compilation process is initiated by typing a special command on the system. When this command

is entered, the name of the file that contains the source program must also be specified. For example,

under Unix, the command to initiate program compilation is called

. If you are using the popular

GNU C compiler, the command you use is

. Typing the line

has the effect of initiating the compilation process with the source program contained in

.

In the first step of the compilation process, the compiler examines each program statement contained

in the source program and checks it to ensure that it conforms to the syntax and semantics of the

language1. If any mistakes are discovered by the compiler during this phase, they are reported to the

user and the compilation process ends right there. The errors then have to be corrected in the source

program (with the use of an editor), and the compilation process must be restarted. Typical errors

reported during this phase of compilation might be due to an expression that has unbalanced

parentheses (syntactic error), or due to the use of a variable that is not “defined” (semantic error).

_1__. Technically speaking, the C compiler normally makes a prepass of the program looking for special statements. This_

_preprocessing phase is described in detail in __Chapter 12__, “__The Preprocessor__.”_

When all the syntactic and semantic errors have been removed from the program, the compiler then

proceeds to take each statement of the program and translate it into a “lower” form. On most systems,

this means that each statement is translated by the compiler into the equivalent statement or statements

in assembly language needed to perform the identical task.

After the program has been translated into an equivalent assembly language program, the next step in

the compilation process is to translate the assembly language statements into actual machine

instructions. This step might or might not involve the execution of a separate program known as an

_assembler_. On most systems, the assembler is executed automatically as part of the compilation

process.

The assembler takes each assembly language statement and converts it into a binary format known as

_object code_, which is then written into another file on the system. This file typically has the same

name as the source file under Unix, with the last letter an “o” (for _object_) instead of a “c”. Under

Windows, the suffix letters “

 typically replace the “c” in the filename.

After the program has been translated into object code, it is ready to be _linked._ This process is once

again performed automatically whenever the

 or

 command is issued under Unix. The purpose

of the linking phase is to get the program into a final form for execution on the computer. If the

program uses other programs that were previously processed by the compiler, then during this phase

the programs are linked together. Programs that are used from the system’s program _library_ are also

searched and linked together with the object program during this phase.

The entire process of compiling and linking a program is often called _building_.

The final linked file, which is in an _executable object_ code format, is stored in another file on the

system, ready to be run or _executed_. Under Unix, this file is called

 by default. Under

Windows, the executable file usually has the same name as the source file, with the  extension

replaced by an

 extension.

To subsequently execute the program, all you do is type in the name of the executable object file. So,

the command

has the effect of _loading_ the program called

 into the computer’s memory and initiating its

execution.

When the program is executed, each of the statements of the program is sequentially executed in turn.

If the program requests any data from the user, known as _input_, the program temporarily suspends its

execution so that the input can be entered. Or, the program might simply wait for an _event_, such as a

mouse being clicked, to occur. Results that are displayed by the program, known as _output_, appear in

a window, sometimes called the _console._ Or, the output might be directly written to a file on the

system.

If all goes well (and it probably won’t the first time the program is executed), the program performs

its intended functions. If the program does not produce the desired results, it is necessary to go back

and reanalyze the program’s logic. This is known as the _debugging phase_, during which an attempt is

made to remove all the known problems or _bugs_ from the program. To do this, it will most likely be

necessary to make changes to the original source program. In that case, the entire process of

compiling, linking, and executing the program must be repeated until the desired results are obtained.

**Integrated Development Environments**

The individual steps involved in developing C programs were outlined earlier, showing typical

commands that would be entered for each step. This process of editing, compiling, running, and

debugging programs is often managed by a single integrated application known as an Integrated

Development Environment, or IDE for short. An IDE is a windows-based program that allows you to

easily manage large software programs, edit files in windows, and compile, link, run, and debug your

programs.

On Mac OS X, Xcode is an IDE supported by Apple that is used by many programmers. Under

Windows, Microsoft Visual Studio is a good example of a popular IDE. All the IDE applications

greatly simplify the entire process involved in program development so it is worth your while to

learn how to use one. Most IDEs also support program development in several different programming

languages in addition to C, such as Objective-C, Java, C#, and C++.

For more information about IDEs, consult Appendix E, “Resources.”

**Language Interpreters**

Before leaving this discussion of the compilation process, note that there is another method used for

analyzing and executing programs developed in a higher-level language. With this method, programs

are not compiled but are _interpreted_. An interpreter analyzes and executes the statements of a

program at the same time. This method usually allows programs to be more easily debugged. On the

other hand, interpreted languages are typically slower than their compiled counterparts because the

program statements are not converted into a low-level form in advance of their execution.

BASIC and JavaScript are two programming languages in which programs are often interpreted and

not compiled. Other examples include the Unix system’s _shell_ and Python. Some vendors also offer

interpreters for the C programming language.

## 2. Compiling and Running Your First Program

In this chapter, you are introduced to the C language so that you can see what programming in C is all

about. What better way to gain an appreciation for this language than by taking a look at an actual

program written in C?

This chapter is short, but you’ll be surprised at how much ground you can cover in a brief chapter,

including

 Writing your first program.

 Modifying it to change its output.

 Understanding the

 function.

 Outputting information with the

 function

 Improving your program’s readability with comments

To begin with, you’ll choose a rather simple example—a program that displays the phrase

“Programming is fun.” in your window. Program 2.1 shows a C program to accomplish this task.

```
Program 2.1 Writing Your First C Program
```

**Click here to view code image**

In the C programming language, lowercase and uppercase letters are distinct. In addition, in C, it does

not matter where on the line you begin typing—you can begin typing your statement at any position on

the line. This fact can be used to your advantage in developing programs that are easier to read. Tab

characters are often used by programmers as a convenient way to indent lines.

**Compiling Your Program**

Returning to your first C program, you first need to type it into a file. Any text editor can be used for

this purpose. Unix users often use an editor such as vi or emacs.

C compilers recognize filenames that end in the two characters “.” and “c” as C programs. So,

assume you type Program 2.1 into a file called

. Next, you need to compile the program.

Using the GNU C compiler, this can be as simple as issuing the

 command at the terminal

followed by the filename, like this:

```
gcc prog1.c
```

If you’re using the standard Unix C compiler, the command is

 instead of

. Here, the text you

typed is entered in bold. The dollar sign is your command prompt if you’re compiling your C program

from the command line. Your actual command prompt might be some characters other than the dollar

sign.

If you make any mistakes keying in your program, the compiler lists them after you enter the

command, typically identifying the line numbers from your program that contain the errors. If, instead,

another command prompt appears, as is shown in the preceding example, no errors were found in

your program.

When the compiler compiles and links your program, it creates an executable version of your

program. Using the GNU or standard C compiler, this program is called

 by default. Under

Windows, it is often called

 instead.

**Running Your Program**

You can now run the executable by simply typing its name on the command line:1

1. _If you get an error like this:_`a.out: No such file or directory`_, then it probably means the_`current`_directory_

_is not in your_`PATH`_. You can either add it to your_`PATH`_or type the following at the command prompt:_`./a.out`.

```
a.out
```

You can also specify a different name for the executable file at the time the program is compiled. This

is done with the

 (that’s the letter O) option, which is followed by the name of the executable. For

example, the command line

```
gcc prog1.c –o prog1
```

compiles the program

, placing the executable in the file

, which can subsequently

be executed just by specifying its name:

```
prog1
```

**Understanding Your First Program**

Take a closer look at your first program. The first line of the program

should be included at the beginning of just about every program you write. It tells the compiler

information about the

 output routine that is used later in the program. Chapter 12, “The

Preprocessor,” discusses in detail what this line does.

The line of the program that reads

informs the system that the name of the program is

, and that it _returns_ an integer value,

which is abbreviated “

.”

 is a special name that indicates precisely _where_ the program

is to begin execution. The open and close parentheses immediately following

 specify that

 is the name of a _function_. The keyword

 that is enclosed in the parentheses specifies

that the function

 takes no arguments (that is, it is _void_ of arguments). These concepts are

explained in great detail in Chapter 7, “Working with Functions.”

**Note**

If you’re using an IDE, you may find that it generates a template

 for you. In such a

case, you may find the first line of

 looks more like this:

**Click here to view code image**

This won’t affect your program’s operation, so just ignore the differences for now.

Now that you have identified

 to the system, you are ready to specify precisely what this

routine is to perform. This is done by enclosing all program statements of the routine within a pair of

curly braces. All program statements included between the braces are taken as part of the

routine by the system. In Program 2.1, you have only two such statements. This statement specifies

that a routine named

 is to be invoked or _called_. The parameter or _argument_ to be passed

to the

 routine is the string of characters

The

 routine is a function in the C library that simply prints or displays its argument (or

arguments, as you will see shortly) on your screen. The last two characters in the string, namely the

backslash () and the letter , are known collectively as the _newline_ character. A newline character

tells the system to do precisely what its name implies—that is, go to a new line. Any characters to be

printed after the newline character then appear on the next line of the display. In fact, the newline

character is similar in concept to the carriage return key on a typewriter. (Remember those?)

All program statements in C _must_ be terminated by a semicolon (). This is the reason for the

semicolon that appears immediately following the closing parenthesis of the

 call.

The last statement in

 that reads

says to finish execution of

, and return to the system a status value of . You can use any

integer here. Zero is used by convention to indicate that the program completed successfully—that is,

without running into any errors. Different numbers can be used to indicate different types of error

conditions that occurred (such as a file not being found). This exit status can be tested by other

programs (such as the Unix shell) to see whether the program ran successfully.

Now that you’ve finished analyzing your first program, you can modify it to also display the phrase

“And programming in C is even more fun.” This can be done by the simple addition of another call to

the

 routine, as shown in Program 2.2. Remember that every C program statement must be

terminated by a semicolon.

```
Program 2.2
```

**Click here to view code image**

If you type in Program 2.2 and then compile and execute it, you can expect the following output in

your program’s output window, sometimes called the “console.”

```
Program 2.2 Output
```

**Click here to view code image**

As you will see from the next program example, it is not necessary to make a separate call to the

 routine for each line of output. Study the program listed in Program 2.3 and try to predict

the results before examining the output. (No cheating now!)

```
Program 2.3 Displaying Multiple Lines of Output
```

**Click here to view code image**

```
Program 2.3 Output
```

**Displaying the Values of Variables**

The

 routine is the most commonly used routine in this book. This is because it provides

an easy and convenient means to display program results. Not only can simple phrases be displayed,

but the values of _variables_ and the results of computations can also be displayed. In fact, Program 2.4

uses the

 routine to display the results of adding two numbers, namely 50 and 25.

```
Program 2.4 Displaying Variables
```

**Click here to view code image**

```
Program 2.4 Output
```

**Click here to view code image**

In Program 2.4, the first C program statement _declares_ the _variable_

 to be of type _integer_. C

requires that all program variables be declared before they are used in a program. The declaration of

a variable specifies to the C compiler how a particular variable will be used by the program. This

information is needed by the compiler to generate the correct instructions to store and retrieve values

into and out of the variable. A variable declared as type

 can only be used to hold integral values;

that is, values without decimal places. Examples of integral values are , , `−`

, and . Numbers

with decimal places, such as 3.14, 2.455, and 27.0, for example, are known as _floating-point_

numbers.

The integer variable

 is used to store the result of the addition of the two integers 50 and 25. A

blank line was intentionally left following the declaration of this variable to visually separate the

variable declarations of the routine from the program statements; this is strictly a matter of style.

Sometimes, the addition of a single blank line in a program can help to make the program more

readable.

The program statement

reads as it would in most other programming languages: The number

 is added (as indicated by the

plus sign) to the number

, and the result is stored (as indicated by the _assignment operator_, the

equal sign) in the variable

.

The

 routine call in Program 2.4 now has two items or _arguments_ enclosed within the

parentheses. These arguments are separated by a comma. The first argument to the

routine is always the character string to be displayed. However, along with the display of the

character string, you might also frequently want to have the value of certain program variables

displayed. In this case, you want to have the value of the variable

 displayed at the terminal after

the characters

are displayed. The percent character inside the first argument is a special character recognized by the

 function. The character that immediately follows the percent sign specifies what _type_ of

value is to be displayed at that point. In the preceding program, the letter  is recognized by the

 routine as signifying that an integer value is to be displayed.2

2. _Note that_`printf`_also allows you to specify_`%d`_format characters to display an integer. This book consistently uses_`%i`

_throughout the remaining chapters._

Whenever the

 routine finds the

 characters inside a character string, it automatically

displays the value of the next argument to the

 routine. Because

 is the next argument

to

, its value is automatically displayed after the characters “The sum of 50 and 25 is ”

are displayed.

Now try to predict the output from Program 2.5.

```
Program 2.5 Displaying Multiple Values
```

**Click here to view code image**

```
Program 2.5 Output
```

**Click here to view code image**

The first program statement declares three variables called

,

, and

 all to be of

type

. This statement could have equivalently been expressed using three separate declaratory

statements as follows:

After the three variables have been declared, the program assigns the value

 to the variable

 and then assigns

 to

. The sum of these two variables is then computed, and the

result is assigned to the variable

.

The call to the

 routine now contains four arguments. Once again, the first argument,

commonly called the _format string_, describes to the system how the remaining arguments are to be

displayed. The value of

 is to be displayed immediately following the display of the “The

sum of ” characters. Similarly, the values of

 and

 are to be printed at the appropriate

points, as indicated by the next two occurrences of the

 characters in the format string.

**Comments**

The final program in this chapter (Program 2.6) introduces the concept of the _comment_. A comment

statement is used in a program to document a program and to enhance its readability. As you will see

from the following example, comments serve to tell the reader of the program—the programmer or

someone else whose responsibility it is to maintain the program—just what the programmer had in

mind when he or she wrote a particular program or a particular sequence of statements.

```
Program 2.6 Using Comments in a Program
```

**Click here to view code image**

```
Program 2.6 Output
```

**Click here to view code image**

There are two ways to insert comments into a C program. A comment can be initiated by the two

characters  and . This marks the _beginning_ of the comment. These types of comments have to be

_terminated_. To end the comment, the characters  and  are used without any embedded spaces. All

characters included between the opening

 and the closing

 are treated as part of the comment

statement and are ignored by the C compiler. This form of comment is often used when comments

span several lines in the program. The second way to add a comment to your program is by using two

consecutive slash characters

. Any characters that follow these slashes up to the end of the line are

ignored by the compiler.

In Program 2.6, four separate comment statements were used. This program is otherwise identical to

Program 2.5. Admittedly, this is a contrived example because only the first comment at the head of the

program is useful. (Yes, it is possible to insert so many comments into a program that the readability

of the program is actually degraded instead of improved!)

The intelligent use of comment statements inside a program cannot be overemphasized. Many times, a

programmer returns to a program that he coded perhaps only six months ago, only to discover to his

dismay that he could not for the life of him remember the purpose of a particular routine or of a

particular group of statements. A simple comment statement judiciously inserted at that particular

point in the program might have saved a significant amount of time otherwise wasted on rethinking the

logic of the routine or set of statements.

It is a good idea to get into the habit of inserting comment statements into the program as the program

is being written or typed in. There are good reasons for this. First, it is far easier to document the

program while the particular program logic is still fresh in your mind than it is to go back and rethink

the logic after the program has been completed. Second, by inserting comments into the program at

such an early stage of the game, you get to reap the benefits of the comments during the debug phase,

when program logic errors are being isolated and debugged. A comment can not only help you read

through the program, but it can also help point the way to the source of the logic mistake. Finally, I

have yet to discover a programmer who actually enjoyed documenting a program. In fact, after you

have finished debugging your program, you will probably not relish the idea of going back to the

program to insert comments. Inserting comments while developing the program makes this sometimes-

tedious task a bit easier to swallow.

This concludes this introductory chapter on developing programs in C. By now, you should have a

good feel as to what is involved in writing a program in C, and you should be able to develop a small

program on your own. In the next chapter, you begin to learn some of the finer intricacies of this

wonderfully powerful and flexible programming language. But first, try your hand at the following

exercises to make certain you understand the concepts presented in this chapter.

**Exercises**

**1.** Type in and run the six programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** Write a program that prints the following text.

**1.** In C, lowercase letters are significant.

**2.**

 is where program execution begins.

**3.** Opening and closing braces enclose program statements in a routine.

**4.** All program statements must be terminated by a semicolon.

**3.** What output would you expect from the following program?

**4.** Write a program that subtracts the value

 from

 and displays the result, together with an

appropriate message, at the terminal.

**5.** Identify the syntactic errors in the following program. Then type in and run the corrected

program to ensure you have correctly identified all the mistakes.

**Click here to view code image**

**6.** What output might you expect from the following program?

**Click here to view code image**

## 3. Variables, Data Types, and Arithmetic Expressions

The true power of programs you create is their manipulation of data. In order to truly take advantage

of this power, you need to better understand the different data types you can use, as well as how to

create and name variables. C has a rich variety of math operators that you can use to manipulate your

data. In this chapter you will cover:

 The

,

,

,

, and

 data types

 Modifying data types with

,

, and

 The rules for naming variables

 Basic math operators and arithmetic expressions

 Type casting

**Understanding Data Types and Constants**

You have already been exposed to the C basic data type

. As you will recall, a variable declared

to be of type

 can be used to contain integral values only—that is, values that do not contain

decimal places.

The C programming language provides four other basic data types:

,

,

, and

. A variable declared to be of type

 can be used for storing floating-point numbers

(values containing decimal places). The

 type is the same as type

, only with roughly

twice the precision. The

 data type can be used to store a single character, such as the letter ’a’,

the digit character ’6’, or a semicolon (’;’) (more on this later). Finally, the

 data type can be

used to store just the values  or . Variables of this type are used for indicating an on/off, yes/no, or

true/false situation. These one-or-the-other choices are also known as binary choices.

In C, any number, single character, or character string is known as a _constant_. For example, the

number 58 represents a constant integer value. The character string

 is an example of a constant character string. Expressions consisting entirely of constant

values are called _constant expressions_. So, the expression

is a constant expression because each of the terms of the expression is a constant value. But if  were

declared to be an integer variable, the expression

would not represent a constant expression because its value would change based on the value of . If

 is 10, the expression is equal to 125, but if  is 200, the expression is equal to −65.

**The Integer Type **`int`

In C, an integer constant consists of a sequence of one or more digits. A minus sign preceding the

sequence indicates that the value is negative. The values

, `−`

, and  are all valid examples of

integer constants. No embedded spaces are permitted between the digits, and values larger than

cannot be expressed using commas. (So, the value

 is not a valid integer constant and must

be written as

.)

Two special formats in C enable integer constants to be expressed in a base other than decimal (base

10). If the first digit of the integer value is a , the integer is taken as expressed in _octal_ notation—

that is, in base 8. In that case, the remaining digits of the value must be valid base-8 digits and,

therefore, must be 0–7. So, to express the value

 in base 8 in C, which is equivalent to the value

 in decimal, the notation

 is used. Similarly, the octal constant

 represents the decimal

value

 (1 × 64 + 7 × 8 + 7). An integer value can be displayed at the terminal in octal notation by

using the format characters

 in the format string of a

 statement. In such a case, the

value is displayed in octal without a leading zero. The format character

 does cause a leading

zero to be displayed before an octal value.

If an integer constant is preceded by a zero and the letter _x_ (either lowercase or uppercase), the value

is taken as being expressed in hexadecimal (base 16) notation. Immediately following the letter _x_ are

the digits of the hexadecimal value, which can be composed of the digits 0–9 and the letters a–f (or

A–F). The letters represent the values 10–15, respectively. So, to assign the hexadecimal value

 to an integer variable called

, the statement

can be used. The format characters

 display a value in hexadecimal format without the leading

,

and using lowercase letters a–f for hexadecimal digits. To display the value with the leading

, you

use the format characters

, as in the following:

**Click here to view code image**

An uppercase x, as in

 or

, can be used to display the leading  and the hexadecimal digits that

follow using uppercase letters.

**Storage Sizes and Ranges**

Every value, whether it’s a character, integer, or floating-point number, has a _range_ of values

associated with it. This range has to do with the amount of storage that is allocated to store a

particular type of data. In general, that amount is not defined in the language. It typically depends on

the computer you’re running, and is, therefore, called _implementation-_ or _machine_-dependent. For

example, an integer might take up 32 bits on your computer, or perhaps it might be stored in 64. You

should never write programs that make any assumptions about the size of your data types. You are,

however, guaranteed that a minimum amount of storage will be set aside for each basic data type. For

example, it’s guaranteed that an integer value will be stored in a minimum of 32 bits of storage, which

is the size of a “word” on many computers.

**The Floating Number Type **`float`

A variable declared to be of type

 can be used for storing values containing decimal places. A

floating-point constant is distinguished by the presence of a decimal point. You can omit digits before

the decimal point or digits after the decimal point, but obviously you can’t omit both. The values

,

, and `−`

 are all valid examples of floating-point constants. To display a floating-point

value at the terminal, the

 conversion characters

 are used.

Floating-point constants can also be expressed in _scientific notation_. The value

 is a floating-

point value expressed in this notation and represents the value

4. The value before the

letter  is known as the _mantissa_, whereas the value that follows is called the _exponent_. This

exponent, which can be preceded by an optional plus or minus sign, represents the power of 10 by

which the mantissa is to be multiplied. So, in the constant

`−`, the

 is the value of the

mantissa and `−` is the value of the exponent. This constant represents the value

−3, or

0.00225. Incidentally, the letter , which separates the mantissa from the exponent, can be written in

either lowercase or uppercase.

To display a value in scientific notation, the format characters

 should be specified in the

 format string. The

 format characters

 can be used to let

decide whether to display the floating-point value in normal floating-point notation or in scientific

notation. This decision is based on the value of the exponent: If it’s less than −4 or greater than 5,

(scientific notation) format is used; otherwise,

 format is used.

Use the

 format characters for displaying floating-point numbers—it produces the most

aesthetically pleasing output.

A _hexadecimal_ floating constant consists of a leading

 or

 followed by one or more decimal or

hexadecimal digits, followed by a  or , followed by an optionally signed binary exponent. For

example,

 represents the value

.

**The Extended Precision Type **`double`

The

 type is very similar to the

 type, but it is used whenever the range provided by a

 variable is not sufficient. Variables declared to be of type

 can store roughly twice

as many significant digits as can a variable of type

. Most computers represent

values using 64 bits.

Unless told otherwise, all floating-point constants are taken as

 values by the C compiler. To

explicitly express a

 constant, append either an  or  to the end of the number, as follows:

To display a

 value, the format characters

,

, or

, which are the same format

characters used to display a

 value, can be used.

**The Single Character Type **`char`

A

 variable can be used to store a single character.1 A character constant is formed by enclosing

the character within a pair of single quotation marks. So

,

, and

 are all valid examples

of character constants. The first constant represents the letter _a_, the second is a semicolon, and the

third is the character zero—which is not the same as the number zero. Do not confuse a character

constant, which is a single character enclosed in single quotes, with a character string, which is any

number of characters enclosed in double quotes.

1. _Appendix A__ discusses methods for storing characters from extended character sets, through special escape sequences,_

_universal characters, and wide characters._

The character constant

—the newline character—is a valid character constant even though it

seems to contradict the rule cited previously. This is because the backslash character is a special

character in the C system and does not actually count as a character. In other words, the C compiler

treats the character

 as a single character, even though it is actually formed by two characters.

There are other special characters that are initiated with the backslash character. Consult Appendix

A, “C Language Summary,” for a complete list.

The format characters

 can be used in a

 call to display the value of a

 variable

at the terminal.

**The Boolean Data Type **`_Bool`

A

 variable is defined in the language to be large enough to store just the values  and . The

precise amount of memory that is used is unspecified.

 variables are used in programs that

need to indicate a Boolean condition. For example, a variable of this type might be used to indicate

whether all data has been read from a file.

By convention,  is used to indicate a false value, and  indicates a true value. When assigning a

value to a

 variable, a value of  is stored as 0 inside the variable, whereas any nonzero value

is stored as 1.

To make it easier to work with

 variables in your program, the standard header file

 defines the values

,

, and

. An example of this is shown in

Program 5.10A in Chapter 5, “Making Decisions.”

In Program 3.1, the basic C data types are used.

```
Program 3.1 Using the Basic Data Types
```

**Click here to view code image**

```
Program 3.1 Output
```

**Click here to view code image**

The first statement of Program 3.1 declares the variable

 to be an integer variable and

also assigns to it an initial value of

, as if the following two statements had been used instead:

In the second line of the program’s output, notice that the value of

, which is assigned to

, is actually displayed as

. In fact, the actual value displayed is

dependent on the particular computer system you are using. The reason for this inaccuracy is the

particular way in which numbers are internally represented inside the computer. You have probably

come across the same type of inaccuracy when dealing with numbers on your pocket calculator. If you

divide 1 by 3 on your calculator, you get the result .33333333, with perhaps some additional 3s

tacked on at the end. The string of 3s is the calculator’s approximation to one third. Theoretically,

there should be an infinite number of 3s. But the calculator can hold only so many digits, thus the

inherent inaccuracy of the machine. The same type of inaccuracy applies here: Certain floating-point

values cannot be exactly represented inside the computer’s memory.

When displaying the values of

 or

 variables, you have the choice of three different

formats. The

 characters are used to display values in a standard manner. Unless told otherwise,

 always displays a

 or

 value to six decimal places rounded. You see

later in this chapter how to select the number of decimal places that are displayed.

The

 characters are used to display the value of a

 or

 variable in scientific

notation. Once again, six decimal places are automatically displayed by the system.

With the

 characters,

 chooses between

 and

 and also automatically removes

from the display any trailing zeroes. If no digits follow the decimal point, it doesn’t display that

either.

In the next-to-last

 statement, the

 characters are used to display the single character

 that you assigned to

 when the variable was declared. Remember that whereas a

character string (such as the first argument to

) is enclosed within a pair of double quotes,

a character constant must always be enclosed within a pair of single quotes.

The last

 shows that a

 variable can have its value displayed using the integer

format characters

.

**Type Specifiers: **`long`**, **`long long`**, **`short`**, **`unsigned`**, and **`signed`

If the specifier

 is placed directly before the

 declaration, the declared integer variable is

of extended range on some computer systems. An example of a

 declaration might be

This declares the variable

 to be a

 integer variable. As with

s and

s, the particular accuracy of a

 variable depends on your particular computer system.

On many systems, an

 and a

 have the same range and either can be used to store

integer values up to 32-bits wide (

31`−`

, or

).

A constant value of type

 is formed by optionally appending the letter  (upper- or

lowercase) onto the end of an integer constant. No spaces are permitted between the number and the

. So, the declaration

**Click here to view code image**

declares the variable

 to be of type

 with an initial value of

.

To display the value of a

 using

, the letter  is used as a modifier before the

integer format characters , , and . This means that the format characters

 can be used to

display the value of a

 in decimal format, the characters

 can display the value in

octal format, and the characters

 can display the value in hexadecimal format.

There is also a

 integer data type, so

**Click here to view code image**

declares the indicated variable to be of the specified extended accuracy, which is guaranteed to be at

least 64 bits wide. Instead of a single letter l, two ls are used in the

 string to display

 integers, as in

.

The

 specifier is also allowed in front of a

 declaration, as follows:

A

 constant is written as a floating constant with the letter  or  immediately

following, such as

To display a

, the  modifier is used. So,

 displays a

 value in

floating-point notation,

 displays the same value in scientific notation, and

 tells

to choose between

 and

.

The specifier

, when placed in front of the

 declaration, tells the C compiler that the

particular variable being declared is used to store fairly small integer values. The motivation for

using

 variables is primarily one of conserving memory space, which can be an issue in

situations in which the program needs a lot of memory and the amount of available memory is limited.

On some machines, a

 takes up half the amount of storage as a regular

 variable

does. In any case, you are guaranteed that the amount of space allocated for a

 will not

be less than 16 bits.

There is no way to explicitly write a constant of type

 in C. To display a

variable, place the letter  in front of any of the normal integer conversion characters:

,

, or

. Alternatively, you can also use any of the integer conversion characters to display

, due to the way they can be converted into integers when they are passed as arguments to the

 routine.

The final specifier that can be placed in front of an

 variable is used when an integer variable

will be used to store only positive numbers. The declaration

declares to the compiler that the variable

 is used to contain only positive values. By

restricting the use of an integer variable to the exclusive storage of positive integers, the accuracy of

the integer variable is extended.

An

 constant is formed by placing the letter  (or ) after the constant, as follows:

You can combine the letters  (or ) and  (or ) when writing an integer constant, so

tells the compiler to treat the constant 20000 as an

.

An integer constant that’s not followed by any of the letters , , , or  and that is too large to fit

into a normal-sized

 is treated as an

 by the compiler. If it’s too small to fit into

an

, the compiler treats it as a

. If it still can’t fit inside a

,

the compiler makes it an

. If it doesn’t fit there, the compiler treats it as a

 if it fits, and as an

 otherwise.

When declaring variables to be of type

,

,

, or

, you can omit the keyword

. Therefore, the

 variable

could have been equivalently declared as follows:

You can also declare

 variables to be

.

The

 qualifier can be used to explicitly tell the compiler that a particular variable is a signed

quantity. Its use is primarily in front of the

 declaration, and further discussion is deferred until

Chapter 13, “More on Data Types.”

Don’t worry if the discussions of these specifiers seem a bit esoteric to you at this point. In later

sections of this book, many of these different types are illustrated with actual program examples.

Chapter 13 goes into more detail about data types and conversions.

Table 3.1 summarizes the basic data types and qualifiers.

**Table 3.1**** Basic Data Types**

**Working with Variables**

Early computer programmers had the onerous task of having to write their programs in the binary

language of the machine they were programming. This meant that computer instructions had to be

hand-coded into binary numbers by the programmer before they could be entered into the machine.

Furthermore, the programmer had to explicitly assign and reference any storage locations inside the

computer’s memory by a specific number or memory address.

Today’s programming languages allow you to concentrate more on solving the particular problem at

hand than worrying about specific machine codes or memory locations. They enable you to assign

symbolic names, known as _variable names_, for storing program computations and results. A variable

name can be chosen by you in a meaningful way to reflect the type of value that is to be stored in that

variable.

In Chapter 2, “Compiling and Running Your First Program,” you used several variables to store

integer values. For example, you used the variable

 in Program 2.4 to store the result of the

addition of the two integers 50 and 25.

The C language allows data types other than just integers to be stored in variables as well, provided

the proper declaration for the variable is made _before_ it is used in the program. Variables can be used

to store floating-point numbers, characters, and even _pointers_ to locations inside the computer’s

memory.

The rules for forming variable names are quite simple: They must begin with a letter or underscore (

_ ) and can be followed by any combination of letters (upper- or lowercase), underscores, or the

digits 0–9. The following is a list of valid variable names.

On the other hand, the following variable names are not valid for the stated reasons:

 cannot be used as a variable name because its use has a special meaning to the C compiler. This

use is known as a reserved name or reserved word. In general, any name that has special significance

to the C compiler cannot be used as a variable name. Appendix A provides a complete list of such

reserved names.

You should always remember that upper- and lowercase letters are distinct in C. Therefore, the

variable names

,

, and

 each refer to a different variable.

Your variable names can be as long as you want, although only the first 63 characters might be

significant, and in some special cases (as described in Appendix A), only the first 31 characters

might be significant. It’s typically not practical to use variable names that are too long—just because

of all the extra typing you have to do. For example, although the following line is valid

**Click here to view code image**

this line

**Click here to view code image**

conveys almost as much information in much less space.

When deciding on the choice of a variable name, keep one recommendation in mind—don’t be lazy.

Pick names that reflect the intended use of the variable. The reasons are obvious. Just as with

comments, meaningful variable names can dramatically increase the readability of a program and pay

off in the debug and documentation phases. In fact, the documentation task is probably greatly reduced

because the program is more self-explanatory.

**Working with Arithmetic Expressions**

In C, just as in virtually all programming languages, the plus sign () is used to add two values, the

minus sign (`−`) is used to subtract two values, the asterisk () is used to multiply two values, and the

slash () is used to divide two values. These operators are known as _binary_ arithmetic operators

because they operate on two values or terms.

You have seen how a simple operation such as addition can be performed in C. Program 3.2 further

illustrates the operations of subtraction, multiplication, and division. The last two operations

performed in the program introduce the notion that one operator can have a higher priority, or

_precedence_, over another operator. In fact, each operator in C has a precedence associated with it.

This precedence is used to determine how an expression that has more than one operator is evaluated:

The operator with the higher precedence is evaluated first. Expressions containing operators of the

same precedence are evaluated either from left to right or from right to left, depending on the

operator. This is known as the _associative_ property of an operator. Appendix A provides a complete

list of operator precedences and their rules of association.

```
Program 3.2 Using the Arithmetic Operators
```

**Click here to view code image**

```
Program 3.2 Output
```

After declaring the integer variables , , , , and

, the program assigns the result of

subtracting  from  to

 and then displays its value with an appropriate

 call.

The next statement

has the effect of multiplying the value of  by the value of  and storing the product in

. The

result of the multiplication is then displayed using a

 call that should be familiar to you by

now.

The next program statement introduces the division operator—the slash. The result of 4, as obtained

by dividing 100 by 25, is displayed by the

 statement immediately following the division

of  by .

On some computer systems, attempting to divide a number by zero results in abnormal termination of

the program.2 Even if the program does not terminate abnormally, the results obtained by such a

division will be meaningless.

2. _This happens using the_`gcc`_compiler under Windows. On Unix systems, the program might not terminate abnormally, and_

_might give 0 as the result of an integer division by zero and “Infinity” as the result of a_`float`_division by zero._

In Chapter 5, you see how you can check for division by zero before the division operation is

performed. If it is determined that the divisor is zero, an appropriate action can be taken and the

division operation can be averted.

The expression

does not produce the result of 2550 (102 × 25); rather, the result as displayed by the corresponding

 statement is shown as 150. This is because C, like most other programming languages,

has rules for the order of evaluating multiple operations or terms in an expression. Evaluation of an

expression generally proceeds from left to right. However, the operations of multiplication and

division are given precedence over the operations of addition and subtraction. Therefore, the

expression

is evaluated as

by the C programming language. (This is the same way this expression would be evaluated if you

were to apply the basic rules of algebra.)

If you want to alter the order of evaluation of terms inside an expression, you can use parentheses. In

fact, the expression listed previously is a perfectly valid C expression. Thus, the statement

could have been substituted in Program 3.2 to achieve identical results. However, if the expression

were used instead, the value assigned to

 would be 2550 because the value of  (

)

would be added to the value of  () before multiplication by the value of  (

) would take place.

Parentheses can also be nested, in which case evaluation of the expression proceeds outward from the

innermost set of parentheses. Just be certain you have as many closed parentheses as you have open

ones.

You will notice from the last statement in Program 3.2 that it is perfectly valid to give an expression

as an argument to

 without having to first assign the result of the expression evaluation to

a variable. The expression

is evaluated according to the rules stated previously as

or

The result of

 is handed to the

 routine.

**Integer Arithmetic and the Unary Minus Operator**

Program 3.3 reinforces what you just learned and introduces the concept of integer arithmetic.

```
Program 3.3 More Examples with Arithmetic Operators
```

**Click here to view code image**

```
Program 3.3 Output
```

Extra blank spaces are inserted between

 and the declaration of , , , and  in the first four

statements to align the declaration of each variable. This helps make the program more readable. You

also might have noticed in each program presented thus far that a blank space was placed around each

operator. This, too, is not required and is done solely for aesthetic reasons. In general, you can add

extra blank spaces just about anywhere that a single blank space is allowed. A few extra presses of

the spacebar prove worthwhile if the resulting program is easier to read.

The expression in the first

 call of Program 3.3 reinforces the notion of operator

precedence. Evaluation of this expression proceeds as follows:

**1.** Because division has higher precedence than addition, the value of  (

) is divided by 5 first.

This gives the intermediate result of 5.

**2.** Because multiplication also has higher precedence than addition, the intermediate result of 5 is

next multiplied by 2, the value of , giving a new intermediate result of 10.

**3.** Finally, the addition of 6 and 10 is performed, giving a final result of 16.

The second

 statement introduces a new twist. You would expect that dividing  by  and

then multiplying by  would return the value of , which has been set to 25. But this does not seem to

be the case, as shown by the output display of 24. It might seem like the computer lost a bit

somewhere along the way. The fact of the matter is that this expression was evaluated using integer

arithmetic.

If you glance back at the declarations for the variables  and , you will recall that they were both

declared to be of type

. Whenever a term to be evaluated in an expression consists of two

integers, the C system performs the operation using integer arithmetic. In such a case, all decimal

portions of numbers are lost. Therefore, when the value of  is divided by the value of , or 25 is

divided by 2, you get an intermediate result of 12 and _not_ 12.5 as you might expect. Multiplying this

intermediate result by 2 gives the final result of 24, thus explaining the “lost” digit. Don’t forget that if

you divide two integers, you always get an integer result. In addition, keep in mind that no rounding

occurs, the decimal value is simply dropped, so integer division that ends up with 12.01, 12.5, or

12.99 will end up with the same value—12.

As you can see from the next-to-last

 statement in Program 3.3, if you perform the same

operation using floating-point values instead of integers, you obtain the expected result.

The decision of whether to use a

 variable or an

 variable should be made based on the

variable’s intended use. If you don’t need any decimal places, use an integer variable. The resulting

program is more efficient—that is, it executes more quickly on many computers. On the other hand, if

you need the decimal place accuracy, the choice is clear. The only question you then must answer is

whether to use a

, or

. The answer to this question depends on the

desired accuracy of the numbers you are dealing with, as well as their magnitude.

In the last

 statement, the value of the variable  is negated by use of the unary minus

operator. A _unary_ operator is one that operates on a single value, as opposed to a binary operator,

which operates on two values. The minus sign actually has a dual role: As a binary operator, it is

used for subtracting two values; as a unary operator, it is used to negate a value.

The unary minus operator has higher precedence than all other arithmetic operators, except for the

unary plus operator (), which has the same precedence. So the expression

results in the multiplication of `−` by . Once again, in Appendix A you will find a table summarizing

the various operators and their precedences.

**The Modulus Operator**

A surprisingly valuable operator, one you may not have experience with, is the modulus operator,

which is symbolized by the percent sign (). Try to determine how this operator works by analyzing

Program 3.4.

```
Program 3.4 Illustrating the Modulus Operator
```

**Click here to view code image**

```
Program 3.4 Output
```

**Click here to view code image**

The first statement inside

 defines and initializes the variables , , , and  in a single

statement.

For a reminder, before a series of statements that use the modulus operator are printed, the first

 statement prints the values of the four variables used in the program. It’s not crucial, but

it’s a nice reminder to help someone follow along with your program. For the remaining

lines, as you know,

 uses the character that immediately follows the percent sign to

determine how to print the next argument. However, if it is another percent sign that follows, the

 routine takes this as an indication that you really intend to display a percent sign and

inserts one at the appropriate place in the program’s output.

You are correct if you concluded that the function of the modulus operator  is to give the remainder

of the first value divided by the second value. In the first example, the remainder after 25 is divided

by 5 and is displayed as 0. If you divide 25 by 10, you get a remainder of 5, as verified by the second

line of output. Dividing 25 by 7 gives a remainder of 4, as shown in the third output line.

The last line of output in Program 3.4 requires a bit of explanation. First, you will notice that the

program statement has been written on two lines. This is perfectly valid in C. In fact, a program

statement can be continued to the next line at any point at which a blank space could be used. (An

exception to this occurs when dealing with character strings—a topic discussed in Chapter 9,

“Character Strings.”) At times, it might not only be desirable, but perhaps even necessary, to continue

a program statement onto the next line. The continuation of the

 call in Program 3.4 is

indented to visually show that it is a continuation of the preceding program statement.

Turn your attention to the expression evaluated in the final statement. You will recall that any

operations between two integer values in C are performed with integer arithmetic. Therefore, any

remainder resulting from the division of two integer values is simply discarded. Dividing 25 by 7, as

indicated by the expression

, gives an intermediate result of 3. Multiplying this value by the

value of , which is 7, produces the intermediate result of 21. Finally, adding the remainder of

dividing  by , as indicated by the expression

, leads to the final result of 25. It is no

coincidence that this value is the same as the value of the variable . In general, the expression

will always equal the value of , assuming of course that  and  are both integer values. In fact, the

modulus operator  is defined to work only with integer values.

As far as precedence is concerned, the modulus operator has equal precedence to the multiplication

and division operators. This implies, of course, that an expression such as

will be evaluated as

**Integer and Floating-Point Conversions**

To effectively develop C programs, you must understand the rules used for the implicit conversion of

floating-point and integer values in C. Program 3.5 demonstrates some of the simple conversions

between numeric data types. You should note that some compilers might give warning messages to

alert you of the fact that conversions are being performed.

```
Program 3.5 Converting Between Integers and Floats
```

**Click here to view code image**

```
Program 3.5 Output
```

**Click here to view code image**

Whenever a floating-point value is assigned to an integer variable in C, the decimal portion of the

number gets truncated. So, when the value of

 is assigned to

 in the previous program, the

number 123.125 is _truncated_, which means that only its integer portion, or 123, is stored in

. The

first line of the program’s output verifies that this is the case.

Assigning an integer variable to a floating variable does not cause any change in the value of the

number; the value is simply converted by the system and stored in the floating variable. The second

line of the program’s output verifies that the value of

 (−150) was correctly converted and stored

in the

 variable

.

The next two lines of the program’s output illustrate two points that must be remembered when

forming arithmetic expressions. The first has to do with integer arithmetic, which was previously

discussed in this chapter. Whenever two operands in an expression are integers (and this applies to

,

,

, and

 integers as well), the operation is carried out under

the rules of integer arithmetic. Therefore, any decimal portion resulting from a division operation is

discarded, even if the result is assigned to a floating variable (as you did in the program). Therefore,

when the integer variable

 is divided by the integer constant

, the system performs the division

as an integer division. The result of dividing −150 by 100, which is −1, is, therefore, the value that is

stored in the

 variable

.

The next division performed in the previous listing involves an integer variable and a floating-point

constant. Any operation between two values in C is performed as a floating-point operation if either

value is a floating-point variable or constant. Therefore, when the value of

 is divided by

,

the system treats the division as a floating-point division and produces the result of −1.5, which is

assigned to the

 variable

.

**The Type Cast Operator**

The last division operation from Program 3.5 that reads

**Click here to view code image**

introduces the type cast operator. The type cast operator has the effect of converting the value of the

variable

 to type

 for purposes of evaluation of the expression. In no way does this operator

permanently affect the value of the variable

; it is a unary operator that behaves like other unary

operators. Because the expression `−` has no permanent effect on the value of , neither does the

expression

.

The type cast operator has a higher precedence than all the arithmetic operators except the unary

minus and unary plus. Of course, if necessary, you can always use parentheses in an expression to

force the terms to be evaluated in any desired order.

As another example of the use of the type cast operator, the expression

is evaluated in C as

because the effect of casting a floating value to an integer is one of truncating the floating-point value.

The expression

produces a result of 1.5, as does the following expression:

**Combining Operations with Assignment: The Assignment Operators**

The C language permits you to join the arithmetic operators with the assignment operator using the

following general format:

In this format, `op` is any of the arithmetic operators, including , `−`, , , and . In addition, `op` can

be any of the bit operators for shifting and masking, which is discussed later.

Consider this statement:

The effect of the so-called “plus equals” operator

 is to add the expression on the right side of the

operator to the expression on the left side of the operator and to store the result back into the variable

on the left-hand side of the operator. So, the previous statement is equivalent to this statement:

The expression

uses the “minus equals” assignment operator to subtract 5 from the value of

 and is

equivalent to this expression:

A slightly more involved expression is

which divides  by whatever appears to the right of the equal sign—or by the sum of  and —and

stores the result in . The addition is performed first because the addition operator has higher

precedence than the assignment operator. In fact, all operators but the comma operator have higher

precedence than the assignment operators, which all have the same precedence.

In this case, this expression is identical to the following:

The motivation for using assignment operators is threefold. First, the program statement becomes

easier to write because what appears on the left side of the operator does not have to be repeated on

the right side. Second, the resulting expression is usually easier to read. Third, the use of these

operators can result in programs that execute more quickly because the compiler can sometimes

generate less code to evaluate an expression.

**Types **`_Complex`** and **`_Imaginary`

Before leaving this chapter it is worthy to note two other types in the language called

 and

 for working with complex and imaginary numbers.

Support for

 and

 types has been part of the ANSI C standard since C99,

although C11 does make it optional. The best way to know if your compiler supports these types is to

examine the summary of data types in Appendix A.

**Exercises**

**1.** Type in and run the five programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** Which of the following are invalid variable names? Why?

**Click here to view code image**

**3.** Which of the following are invalid constants? Why?

**Click here to view code image**

**4.** Write a program that converts 27® from degrees Fahrenheit (F) to degrees Celsius (C) using

the following formula:

```
C
F
```

**5.** What output would you expect from the following program?

**6.** Write a program to evaluate the polynomial shown here:

```
x
x
```

for _x_ = 2.55.

**7.** Write a program that evaluates the following expression and displays the results (remember to

use exponential format to display the result):

**Click here to view code image**

**8.** To round off an integer  to the next largest even multiple of another integer , the following

formula can be used:

For example, to round off 256 days to the next largest number of days evenly divisible by a

week, values of

 and

 can be substituted into the preceding formula as

follows:

**Click here to view code image**

**9.** Write a program to find the next largest even multiple for the following values of  and :

## 4. Program Looping

One of the great powers of computers is their ability to perform repeated calculations. The C program

has a few constructs specifically designed to handle these situations when you need to use the same

code repeatedly. This chapter will help you understand these tools, including

 The

 statement

 The

 statement

 The

 statement

 The

 statement

 The

 statement

**Triangular Numbers**

If you arrange 15 dots in the shape of a triangle, you end up with an arrangement that might look

something like this:

The first row of the triangle contains one dot, the second row contains two dots, and so on. In general,

the number of dots it takes to form a triangle containing _n_ rows is the sum of the integers from 1

through _n_. This sum is known as a _triangular number_. If you start at 1, the fourth triangular number is

the sum of the consecutive integers 1 through 4 (1 + 2 + 3 + 4), or 10.

Suppose you want to write a program that calculates and displays the value of the eighth triangular

number at the terminal. Obviously, you could easily calculate this number in your head, but for the

sake of argument, assume that you want to write a program in C to perform this task. Such a program

is shown in Program 4.1.

The technique of Program 4.1 works fine for calculating relatively small, triangular numbers. But

what happens if you need to find the value of the 200th triangular number, for example? It certainly

would be tedious to modify Program 4.1 to explicitly add up all of the integers from 1 to 200. Luckily,

there is an easier way.

```
Program 4.1 Calculating the Eighth Triangular Number
```

**Click here to view code image**

```
Program 4.1 Output
```

**Click here to view code image**

One of the fundamental properties of a computer is its ability to repetitively execute a set of

statements. These _looping_ capabilities enable you to develop concise programs containing repetitive

processes that could otherwise require thousands or even millions of program statements to perform.

The C programming language contains three different program statements for program looping. They

are known as the

 statement, the

 statement, and the

 statement. Each of these statements

is described in detail in this chapter.

**The **`for`** Statement**

Let’s dive right in and take a look at a program that uses the

 statement. The purpose of Program

4.2 is to calculate the 200th triangular number. See if you can determine how the

 statement

works.

```
Program 4.2 Calculating the 200th Triangular Number
```

**Click here to view code image**

```
Program 4.2 Output
```

**Click here to view code image**

Some explanation is needed for Program 4.2. The method employed to calculate the 200th triangular

number is really the same as that used to calculate the 8th triangular number in Program 4.1—the

integers from 1 to 200 are summed. The

 statement provides the mechanism that enables you to

avoid having to explicitly write out each integer from 1 to 200. In a sense, this statement is used to

“generate” these numbers for you.

The general format of the

 statement is as follows:

**Click here to view code image**

```
init_expression; loop_condition; loop_expression
```

```
program statement (or statements)
```

The three expressions that are enclosed within the parentheses—`init_expression`,

`loop_condition`, and `loop_expression`—set up the environment for the program loop. The

program statement that immediately follows (which is, of course, terminated by a semicolon) can be

any valid C program statement and constitutes the body of the loop. This statement is executed as

many times as specified by the parameters set up in the

 statement.

The first component of the

 statement, labeled `init_expression`, is used to set the initial

values _before_ the loop begins. In Program 4.2, this portion of the

 statement is used to set the

initial value of  to . As you can see, an assignment is a valid form of an expression.

The second component of the

 statement are the condition or conditions that are necessary _for_ the

loop to continue. In other words, looping continues _as long as_ this condition is satisfied. Once again

referring to Program 4.2, note that the `loop_condition` of the

 statement is specified by the

following _relational expression_:

This expression can be read as “ less than or equal to 200.” The “less than or equal to” operator

(which is the less than character  followed immediately by the equal sign ) is only one of several

relational operators provided in the C programming language. These operators are used to test

specific conditions. The answer to the test is “yes” or, more commonly, TRUE if the condition is

satisfied and “no” or FALSE if the condition is not satisfied.

**Relational Operators**

Table 4.1 lists all the relational operators that are available in C.

**Table 4.1**** Relational Operators**

The relational operators have lower precedence than all arithmetic operators. This means, for

example, that the following expression

is evaluated as

as you would expect. It would be TRUE if the value of  were less than the value of

 and

FALSE otherwise.

Pay particular attention to the “is equal to” operator

 and do not confuse its use with the assignment

operator . The expression

tests if the value of  is equal to , whereas the expression

assigns the value  to the variable .

The choice of which relational operator to use obviously depends on the particular test being made

and in some instances on your particular preferences. For example in Program 4.2, the relational

expression

can be equivalently expressed as

The program statement that forms the body of the

 loop

**Click here to view code image**

is repetitively executed _as long as the result of the relational test is TRUE_, or in this case, as long as

the value of  is less than or equal to

. This program statement has the effect of adding the value

of

 to the value of  and storing the result back in the value of

.

When the `loop_condition` is no longer satisfied, execution of the program continues with the

program statement immediately following the

 loop. In your program, execution continues with

the

 statement after the loop has terminated.

The final component of the

 statement contains an expression that is evaluated each time _after_ the

body of the loop is executed. In Program 4.2, this `loop_expression` adds 1 to the value of .

Therefore, the value of  is incremented by 1 each time after its value has been added into the value

of

 and ranges in value from  to

.

It is worth noting that the last value that  attains, namely

, is _not_ added into the value of

 because the loop is terminated _as soon as_ the looping condition is no longer

satisfied, or as soon as  equals

.

In summary, execution of the

 statement proceeds as follows:

**1.** The initial expression is evaluated first. This expression usually sets a variable that will be

used inside the loop, generally referred to as an _index_ variable, to some initial value such as

or .

**2.** The looping condition is evaluated. If the condition is not satisfied (the expression is FALSE),

the loop is immediately terminated. Otherwise, execution continues with the program statement

that immediately follows the loop.

**3.** The program statement that constitutes the body of the loop is executed.

**4.** The looping expression is evaluated. This expression is generally used to change the value of

the index variable, frequently by adding an incremental variable to it or subtracting an

decremental variable from it.

**5.** Return to step 2.

Remember that the looping condition is evaluated immediately on entry into the loop, before the body

of the loop has even executed one time. Also, remember not to put a semicolon after the close

parenthesis at the end of the loop (this immediately ends the loop).

Because Program 4.2 actually generates all of the first 200 triangular numbers on its way to its final

goal, it might be nice to generate a table of these numbers. To save space, however, let’s assume that

you just want to print a table of the first 10 triangular numbers. Program 4.3 performs precisely this

task!

```
Program 4.3 Generating a Table of Triangular Numbers
```

**Click here to view code image**

```
Program 4.3 Output
```

**Click here to view code image**

It is always a good idea to add some extra

 statements to a program to provide more

meaning to the output. In Program 4.3, the purpose of the first three

 statements is simply

to provide a general heading and to label the columns of the output. Notice that the first

statement contains two newline characters. As you would expect, this has the effect of not only

advancing to the next line, but also inserting an extra blank line into the display.

After the appropriate headings have been displayed, the program proceeds to calculate the first 10

triangular numbers. The variable  is used to count the current number whose “sum from  to

 you

are computing, whereas the variable

 is used to store the value of triangular

number .

Execution of the

 statement commences by setting the value of the variable  to . Remember that

the program statement immediately following the

 statement constitutes the body of the program

loop. But what happens if you want to repetitively execute not just a single program statement, but a

group of program statements? This can be accomplished by enclosing all such program statements

within a pair of braces. The system then treats this group or _block_ of statements as a single entity. In

general, any place in a C program that a single statement is permitted, a block of statements can be

used, provided that you remember to enclose the block within a pair of braces.

Therefore, in Program 4.3, both the expression that adds  into the value of

and the

 statement that immediately follows constitute the body of the program loop. Pay

particular attention to the way the program statements are indented. It is easy to determine which

statements form part of the

 loop. You should also note that programmers use different coding

styles. Some prefer to type the loop this way:

**Click here to view code image**

Here, the opening brace is placed on the next line after the

. This is strictly a matter of taste and

has no effect on the program.

The next triangular number is calculated by simply adding the value of  to the previous triangular

number. This time, the “plus equals” operator is used, which was introduced in Chapter 3, “Variables,

Data Types, and Arithmetic Expressions.” Recall that the expression

is equivalent to the expression

**Click here to view code image**

The first time through the

 loop, the “previous” triangular number is , so the new value of

 when  is equal to  is simply the value of , or . The values of  and

 are then displayed, with an appropriate number of blank spaces inserted in

the format string to ensure that the values of the two variables line up under the appropriate column

headings.

Because the body of the loop has now been executed, the looping expression is evaluated next. The

expression in this

 statement appears a bit strange, however. It seems like you made a

typographical mistake and meant to insert the expression

instead of the funny-looking expression

The expression

 is actually a perfectly valid C expression. It introduces you to a new (and rather

unique) operator in the C programming language—the _increment operator_. The function of the double

plus sign—or the increment operator—is to add 1 to its operand. Because addition by 1 is such a

common operation in programs, a special operator was created solely for this purpose. Therefore, the

expression

 is equivalent to the expression

. Although it might appear that

 is more readable, you will soon become familiar with the function of this operator and will even

learn to appreciate its succinctness.

Of course, no programming language that offered an increment operator to add 1 would be complete

without a corresponding operator to subtract 1. The name of this operator is the _decrement operator_

and is symbolized by the double minus sign. So, an expression in C that reads

**Click here to view code image**

can be equivalently expressed using the decrement operator as

Some programmers prefer to put the

 or

 after the variable name, as in

 or

. This is a matter of personal preference for the example shown in the

statement. However, as you’ll learn in Chapter 10, “Pointers,” the pre- or post-nature of the operator

does come into play when used in more complex expressions.

**Aligning Output**

One slightly disturbing thing that you might have noticed in Program 4.3’s output is the fact that the

10th triangular number does not quite line up under the previous triangular numbers. This is because

the number 10 takes up two print positions, whereas the previous values of , 1 through 9, took up

only one print position. Therefore, the value

 is effectively “pushed over” one extra position in the

display. This minor annoyance can be corrected if you substitute the following

 statement

in place of the corresponding statement from Program 4.3.

**Click here to view code image**

To verify that this change does the trick, here is the output from the modified program (we’ll call it

Program 4.3A).

```
Program 4.3A Output
```

The primary change made to the

 statement was the inclusion of a _field width_

_specification_. The characters

 tell the

 routine that not only do you want to display

the value of an integer at that particular point, but you also want the size of the integer to be displayed

to take up two columns in the display. Any integer that would normally take up less than two columns

(that is, the integers 0 through 9) are displayed with a _leading_ space. This is known as _right_

_justification_.

Thus, by using a field width specification of

, you guarantee that at least two columns are used

for displaying the value of  and, therefore, you ensure that the values of

 are

lined up.

If the value that is to be displayed requires more columns than are specified by the field width,

 simply ignores the field width specification and uses as many columns as are necessary

to display the value.

Field width specifications can also be used for displaying values other than integers. You will see

some examples of this in programs that are coming up shortly.

**Program Input**

Program 4.2 calculates the 200th triangular number—and nothing more. If you want to calculate the

50th or the 100th triangular number instead, you have to go back and change the program so that the

 loop is executed the correct number of times. You also have to change the

 statement

to display the correct message.

An easier solution might be if you could somehow have the program ask which triangular number you

want to calculate. Then, after you provide your answer, the program could calculate the desired

triangular number for you. Such a solution can be effected in C by using a routine called

.

The

 routine is very similar in concept to the

 routine. Whereas the

routine is used to display values at the terminal, the

 routine enables you to type values _into_

the program. Program 4.4 asks the user which triangular number should be calculated, proceeds to

calculate that number, and then displays the results.

```
Program 4.4 Asking the User for Input
```

**Click here to view code image**

In Program 4.4 output, the number typed in by the user (100) is set in bold type to distinguish it from

the output displayed by the program.

```
Program 4.4 Output
```

**Click here to view code image**

```
100
```

According to the output, the number 100 was typed in by the user. The program then proceeded to

calculate the 100th triangular number and displayed the result of 5050 at the terminal. The user could

have instead typed in the number 10, or 30, if he desired to calculate those particular triangular

numbers.

The first

 statement in Program 4.4 is used to prompt the user to type in a number. Of

course, it is always nice to remind the user what it is you want entered. After the message is printed,

the

 routine is called. The first argument to

 is the format string and is very

similar to the format string used by

. In this case, the format string doesn’t tell the system

what types of values are to be displayed but rather what types of values are to be read in from the

terminal. Like

, the

 characters are used to specify an integer value.

The second argument to the

 routine specifies _where_ the value that is typed in by the user is

to be stored. The  character before the variable

 is necessary in this case. Don’t worry

about its function here, though. Chapter 10 discusses this character, which is actually an operator, in

great detail. Always remember to put the leading  in front of the variable name in the

function call. If you forget, it causes unpredictable results and might cause your program to terminate

abnormally.

Given the preceding discussion, you can now see that the

 call from Program 4.4 specifies

that an integer value is to be read from the terminal and stored in the variable

. This value

represents the particular triangular number that the user wants to calculate.

After this number has been typed in (and the “Return” or “Enter” key on the keyboard pressed to

signal that typing of the number is completed), the program then proceeds to calculate the requested

triangular number. This is done in the same way as in Program 4.2—the only difference being that

instead of using 200 as the limit,

 is used.

**Note**

Pressing the Enter key on a keyboard with a numeric keypad may not cause the number you

enter to be sent to the program. Use the Return key on your keyboard instead.

After the desired triangular number has been calculated, the results are displayed, and execution of

the program is then complete.

**Nested **`for`** Loops**

Program 4.4 gives the user the flexibility to have the program calculate any triangular number that is

desired. However, if the user has a list of five triangular numbers to be calculated, she can simply

execute the program five times, each time typing in the next triangular number from the list to be

calculated.

Another way to accomplish this same goal, and a far more interesting method as far as learning about

C is concerned, is to have the program handle the situation. This can best be accomplished by

inserting a loop in the program to simply repeat the entire series of calculations five times. You know

by now that the

 statement can be used to set up such a loop. Program 4.5 and its associated

output illustrate this technique.

```
Program 4.5 Using Nested for Loops
```

**Click here to view code image**

```
Program 4.5 Output
```

**Click here to view code image**

```
12
25
50
75
83
```

The program consists of two levels of

 statements. The outermost

 statement

**Click here to view code image**

specifies that the program loop is to be executed precisely five times. This can be seen because the

value of

 is initially set to  and is incremented by 1 _until_ it is no longer less than or equal

to  (in other words, until it reaches ).

Unlike the previous program examples, the variable

 is not used anywhere else within the

program. Its function is solely as a loop counter in the

 statement. Nevertheless, because it _is_ a

variable, it must be declared in the program.

The program loop actually consists of all the remaining program statements, as indicated by the

braces. It might be easier for you to comprehend the way this program operates if you conceptualize it

as follows:

**Click here to view code image**

```
Get the number from the user.
Calculate the requested triangular number.
Display the result.
```

The portion of the loop referred to in the preceding as _Calculate the requested triangular number_

actually consists of setting the value of the variable

 to  _plus_ the

 loop

that calculates the triangular number. Thus, you see that you have a

 statement that is actually

contained _within_ another

 statement. This is perfectly valid in C, and nesting can continue even

further to any desired level.

The proper use of indentation becomes even more critical when dealing with more sophisticated

program constructs, such as nested

 statements. You can easily determine which statements are

contained within each

 statement. (To see how unreadable a program can be if correct attention

isn’t paid to formatting, see exercise 5 at the end of this chapter.)

`for`** Loop Variants**

Some syntactic variations are permitted in forming the

 loop. When writing a

 loop, you

might discover that you have more than one variable that you want to initialize before the loop begins

or more than one expression that you want to evaluate each time through the loop.

**Multiple Expressions**

You can include multiple expressions in any of the fields of the

 loop, provided that you separate

such expressions by commas. For example, in the

 statement that begins

**Click here to view code image**

the value of  is set to  _and_ the value of  is set to  before the loop begins. The two expressions

 and

 are separated from each other by a comma, and both expressions are considered

part of the `init_expression` field of the loop. As another example, the

 loop that starts

**Click here to view code image**

sets up two index variables,  and ; the former initialized to  and the latter to

 before the loop

begins. Each time after the body of the loop is executed, the value of  is incremented by 1, whereas

the value of  is decremented by 10.

**Omitting Fields**

Just as the need might arise to include more than one expression in a particular field of the

statement, the need might arise to _omit_ one or more fields from the statement. This can be done simply

by omitting the desired field and marking its place with a semicolon. The most common application

for the omission of a field in the

 statement occurs when there is no initial expression that needs

to be evaluated. The `init_expression` field can simply be “left blank” in such a case, as long as

the semicolon is still included:

This statement might be used if  were already set to some initial value before the loop was entered.

A

 loop that has its `looping_condition` field omitted effectively sets up an infinite loop;

that is, a loop that is theoretically executed forever. Such a loop can be used provided there is some

other means used to exit from the loop (such as executing a

,

, or

 statement as

discussed elsewhere in this book).

**Declaring Variables**

You can also declare variables as part of your initial expression inside a

 loop. This is done

using the normal ways you’ve defined variables in the past. For example, the following can be used to

set up a

 loop with an integer variable

 both defined and initialized to the value :

**Click here to view code image**

The variable

 is only known throughout the execution of the

 loop and cannot be

accessed outside the loop. As another example, the following

 loop

**Click here to view code image**

defines two integer variables and sets their values accordingly.

**The **`while`** Statement**

The

 statement further extends the C language’s repertoire of looping capabilities. The syntax

of this frequently used construct is as follows:

**Click here to view code image**

```
expression
program statement (or statements)
```

The `expression` specified inside the parentheses is evaluated. If the result of the

evaluation is TRUE, the `program statement` that immediately follows is executed. After

execution of this statement (or statements if enclosed in braces), the `expression` is once again

evaluated. If the result of the evaluation is TRUE, the `program statement` is once again

executed. This process continues until the `expression` finally evaluates as FALSE, at which point

the loop is terminated. Execution of the program then continues with the statement that follows the

`program statement`.

As an example of its use, Program 4.6 sets up a

 loop, which merely counts from 1 to 5.

```
Program 4.6 Introducing the
 Statement
```

**Click here to view code image**

```
Program 4.6 Output
```

The program initially sets the value of

 to . Execution of the

 loop then begins.

Because the value of

 is less than or equal to , the statement that immediately follows is

executed. The braces serve to define both the

 statement and the statement that increments

 as the body of the

 loop. From the output of the program, you can readily observe that

this loop is executed precisely 5 times, or until the value of

 reaches .

You might have realized from this program that you could have readily accomplished the same task by

using a

 statement. In fact, a

 statement can always be translated into an equivalent

statement, and vice versa. For example, the general

 statement

**Click here to view code image**

```
init_expression
loop_condition
loop_expression
program statement (or statements)
```

can be equivalently expressed in the form of a

 statement as

**Click here to view code image**

```
init_expression
loop_condition
program statement (or statements)
loop_expression;
```

After you become familiar with the use of the

 statement, you will gain a better feel as to when

it seems more logical to use a

 statement and when to use a

 statement.

In general, a loop executed a predetermined number of times is a prime candidate for implementation

as a

 statement. Also, if the initial expression, looping expression, and looping condition all

involve the same variable, the

 statement is probably the right choice.

The next program provides another example of the use of the

 statement. The program

computes the _greatest common divisor_ of two integer values. The greatest common divisor (_gcd_) of

two integers is the largest integer value that evenly divides the two integers. For example, the _gcd_ of

10 and 15 is 5 because 5 is the largest integer that evenly divides both 10 and 15.

There is a procedure or _algorithm_ that can be followed to arrive at the _gcd_ of two arbitrary integers.

This algorithm is based on a procedure originally developed by Euclid around 300 B.C., and can be

stated as follows:

**Problem:**

Find the greatest common divisor of two nonnegative integers _u_ and _v_.

**Step 1:**

If _v_ equals , then you are done and the _gcd_ is equal to _u_.

**Step 2:**

Calculate _temp = u % v_, _u = v_, _v = temp_, and go back to step 1.

Don’t concern yourself with the details of how the preceding algorithm works—simply take it on

faith. Focus more here on developing the program to find the greatest common divisor than on

performing an analysis of how the algorithm works.

After the solution to the problem of finding the greatest common divisor has been expressed in terms

of an algorithm, it becomes a much simpler task to develop the computer program. An analysis of the

steps of the algorithm reveals that step 2 is repetitively executed as long as the value of _v_ is not equal

to . This realization leads to the natural implementation of this algorithm in C with the use of a

 statement.

Program 4.7 finds the _gcd_ of two nonnegative integer values typed in by the user.

```
Program 4.7 Finding the Greatest Common Divisor
```

**Click here to view code image**

```
Program 4.7 Output
```

**Click here to view code image**

```
150 35
Program 4.7 Output (Rerun)
```

**Click here to view code image**

```
1026 405
```

The double

 characters in the

 call indicate that two integer values are to be entered

from the keyboard. The first value that is entered is stored in the integer variable , whereas the

second value is stored in the variable . When the values are actually entered from the terminal, they

can be separated from each other by one or more blank spaces or by a carriage return.

After the values have been entered from the keyboard and stored in the variables  and , the

program enters a

 loop to calculate their greatest common divisor. After the

 loop is

exited, the value of , which represents the _gcd_ of  and the original value of , is displayed at the

terminal, together with an appropriate message.

Program 4.8 illustrates another use of the

 statement, the task of reversing the digits of an

integer that is entered from the terminal. For example, if the user types in the number 1234, you want

the program to reverse the digits of this number and display the result of 4321.

To write such a program, you first must come up with an algorithm that accomplishes the stated task.

Frequently, an analysis of your own method for solving the problem leads to the development of an

algorithm. To reverse the digits of a number, the method of solution can be simply stated as

“successively read the digits of the number from right to left.” You can have a computer program

“successively read” the digits of the number by developing a procedure to successively isolate or

“extract” each digit of the number, beginning with the rightmost digit. The extracted digit can be

subsequently displayed at the terminal as the next digit of the reversed number.

You can extract the rightmost digit from an integer number by taking the remainder of the integer after

it is divided by 10. For example, 1234 % 10 gives the value 4, which is the rightmost digit of 1234,

and is also the first digit of the reversed number. (Remember the modulus operator, which gives the

remainder of one integer divided by another.) You can get the next digit of the number by using the

same process if you first divide the number by 10, bearing in mind the way integer division works.

Thus, 1234 / 10 gives a result of 123, and 123 % 10 gives us 3, which is the next digit of your

reversed number.

This procedure can be continued until the last digit has been extracted. In the general case, you know

that the last digit of the number has been extracted when the result of the last integer division by 10 is

0.

```
Program 4.8 Reversing the Digits of a Number
```

**Click here to view code image**

```
Program 4.8 Output
13579
```

Each digit is displayed as it is extracted by the program. Notice that you did not include a newline

character inside the

 statement contained in the

 loop. This forces each successive

digit to be displayed on the same line. The final

 call at the end of the program contains

just a newline character, which causes the cursor to advance to the start of the next line.

**The **`do`** Statement**

The two looping statements discussed so far in this chapter both make a test of the conditions _before_

the loop is executed. Therefore, the body of the loop might never be executed at all if the conditions

are not satisfied. When developing programs, it sometimes becomes desirable to have the test made at

the _end_ of the loop rather than at the beginning. Naturally, the C language provides a special language

construct to handle such a situation. This looping statement is known as the

 statement. The syntax

of this statement is as follows:

**Click here to view code image**

```
program statement (or statements)
loop_expression
```

Execution of the

 statement proceeds as follows: the `program statement` is executed first.

Next, the `loop_expression` inside the parentheses is evaluated. If the result of evaluating the

`loop_expression` is TRUE, the loop continues and the `program statement` is once again

executed. As long as evaluation of the `loop_expression` continues to be TRUE, the `program`

`statement` is repeatedly executed. When evaluation of the expression proves FALSE, the loop is

terminated, and the next statement in the program is executed in the normal sequential manner.

The

 statement is simply a transposition of the

 statement, with the looping conditions

placed at the end of the loop rather than at the beginning.

Remember that, unlike the

 and

 loops, the

 statement guarantees that the body of the

loop is executed at least once.

In Program 4.8, you used a

 statement to reverse the digits of a number. Go back to that

program and try to determine what would happen if you typed in the number 0 instead of 13579. The

loop of the

 statement would never be executed, and you would simply end up with a blank

line in your display (as a result of the display of the newline character from the second

statement). If you use a

 statement instead of a

 statement, you are assured that the program

loop executes at least once, thus guaranteeing the display of at least one digit in all cases. Program

4.9 shows this revised program.

```
Program 4.9 Implementing a Revised Program to Reverse the Digits of a Number
```

**Click here to view code image**

```
Program 4.9 Output
13579
Program 4.9 Output (Rerun)
0
```

As you can see from the program’s output, when 0 is keyed into the program, the program correctly

displays the digit 0.

**The **`break`** Statement**

Sometimes when executing a loop, it becomes desirable to leave the loop as soon as a certain

condition occurs (for instance, you detect an error condition, or you reach the end of your data

prematurely). The

 statement can be used for this purpose. Execution of the

 statement

causes the program to immediately exit from the loop it is executing, whether it’s a

,

, or

 loop. Subsequent statements in the loop are skipped, and execution of the loop is terminated.

Execution continues with whatever statement follows the loop.

If a

 is executed from within a set of nested loops, only the innermost loop in which the

 is executed is terminated.

The format of the

 statement is simply the keyword

 followed by a semicolon:

**The **`continue`** Statement**

The

 statement is similar to the

 statement except it doesn’t cause the loop to

terminate. Rather, as its name implies, this statement causes the loop in which it is executed to be

continued. At the point that the

 statement is executed, any statements in the loop that

appear _after_ the

 statement are automatically skipped. Execution of the loop otherwise

continues as normal.

The

 statement is most often used to bypass a group of statements inside a loop based

upon some condition, but to otherwise continue execution of the loop. The format of the

statement is simply

Don’t use the

 or

 statements until you become very familiar with writing program

loops and gracefully exiting from them. These statements are too easy to abuse and can result in

programs that are hard to follow.

Now that you are familiar with all the basic looping constructs provided by the C language, you are

ready to learn about another class of language statements that enable you to make decisions during the

execution of a program. These decision-making capabilities are described in detail in Chapter 5,

“Making Decisions.” First, try the exercises that follow to be certain you understand how to work

with loops in C.

**Exercises**

**1.** Type in and run the nine programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** Write a program to generate and display a table of _n_ and _n_2, for integer values of _n_ ranging

from 1 to 10. Be certain to print appropriate column headings.

**3.** A triangular number can also be generated by the formula

for any integer value of _n_. For example, the 10th triangular number, 55, can be generated by

substituting 10 as the value for _n_ in the preceding formula. Write a program that generates a

table of triangular numbers using the preceding formula. Have the program generate every fifth

triangular number between 5 and 50 (that is, 5, 10, 15, ..., 50).

**4.** The factorial of an integer _n_, written _n!_, is the product of the consecutive integers  through .

For example, 5 factorial is calculated as

**Click here to view code image**

Write a program to generate and print a table of the first 10 factorials.

**5.** The following perfectly valid C program was written without much attention paid to its format.

As you will observe, the program is not very readable. (And believe it or not, it is even

possible to make this program significantly more unreadable!) Using the programs presented in

this chapter as examples, reformat the program so that it is more readable. Then type the

program into the computer and run it.

**Click here to view code image**

**6.** A minus sign placed in front of a field width specification causes the field to be displayed _left-_

_justified_. Substitute the following

 statement for the corresponding statement in

Program 4.2, run the program, and compare the outputs produced by both programs.

**Click here to view code image**

**7.** A decimal point before the field width specification in a

 statement has a special

purpose. Try to determine its purpose by typing in and running the following program.

Experiment by typing in different values each time you are prompted.

**Click here to view code image**

**8.**Program 4.5 allows the user to type in only five different numbers. Modify that program so that

the user can type in the number of triangular numbers to be calculated.

**9.** Rewrite Programs 4.2 through 4.5, replacing all uses of the

 statement with equivalent

 statements. Run each program to verify that both versions are identical.

**10.** What would happen if you typed a negative number into Program 4.8? Try it and see.

**11.** Write a program that calculates the sum of the digits of an integer. For example, the sum of the

digits of the number 2155 is 2 + 1 + 5 + 5 or 13. The program should accept any arbitrary

integer typed in by the user.

## 5. Making Decisions

In Chapter 4, “Program Looping,” you learned that one of the fundamental properties of a computer is

its capability to repetitively execute a sequence of instructions. But another fundamental property lies

in its capability to make decisions. You saw how these decision-making powers were used in the

execution of the various looping statements to determine when to terminate the program loop. Without

such capabilities, you would never be able to “get out” of a program loop and would end up

executing the same sequence of statements over and over again, theoretically forever (which is why

such a program loop is called an infinite loop).

The C programming language also provides several other decision-making constructs, which are

covered in this chapter:

 The

 statement

 The

 statement

 The conditional operator

**The **`if`** Statement**

The C programming language provides a general decision-making capability in the form of a language

construct known as the

 statement. The general format of this statement is as follows:

```
expression
program statement
```

Imagine that you could translate a statement such as “If it is not raining, then I will go swimming” into

the C language. Using the preceding format for the

 statement, this might be “written” in C as

follows:

The

 statement is used to stipulate execution of a program statement (or statements if enclosed in

braces) based upon specified conditions. I will go swimming if it is not raining. Similarly, in the

program statement

**Click here to view code image**

the

 statement is executed _only_ if the value of

 is greater than the value of

; otherwise, it is ignored.

An actual program example helps drive this point home. Suppose you want to write a program that

accepts an integer typed in from the terminal and then displays the absolute value of that integer. A

straightforward way to calculate the absolute value of an integer is to simply negate the number if it is

less than zero. The use of the phrase “if it is less than zero” in the preceding sentence signals that a

decision must be made by the program. This decision can be affected by the use of an

 statement,

as shown in Program 5.1.

```
Program 5.1 Calculating the Absolute Value of an Integer
```

**Click here to view code image**

```
Program 5.1 Output
```

**Click here to view code image**

```
-100
Program 5.1 Output (Rerun)
```

**Click here to view code image**

```
2000
```

The program was run twice to verify that it is functioning properly. Of course, it might be desirable to

run the program several more times to get a higher level of confidence so that you know it is indeed

working correctly, but at least you know that you have checked both possible outcomes of the

decision made by the program.

After a message is displayed to the user and the integer value that is entered is stored in

, the

program tests the value of

 to see if it is less than zero. If it is, the following program

statement, which negates the value of

, is executed. If the value of

 is not less than

zero, this program statement is automatically skipped. (If it is already positive, you don’t want to

negate it.) The absolute value of

 is then displayed by the program, and program execution

ends.

Look at Program 5.2, which uses the

 statement. Imagine that you have a list of grades for which

you want to compute the average. But in addition to computing the average, suppose that you also

need a count of the number of failing grades in the list. For the purposes of this problem, assume that a

grade less than 65 is considered a failing grade.

The notion of keeping count of the number of failing grades indicates that you must make a decision as

to whether a grade qualifies as a failing grade. Once again, the

 statement comes to the rescue.

```
Program 5.2 Calculating the Average of a Set of Grades and Counting the Number of Failing
Test Grades
```

**Click here to view code image**

```
Program 5.2 Output
```

**Click here to view code image**

```
7
93
63
87
65
62
88
76
```

The variable

, which is used to keep a cumulative total of the grades as they are typed

in, is initially set to . The number of failing test grades is stored in the variable

,

whose value also is initially set to . The variable

 is declared to be of type

because the average of a set of integers is not necessarily an integer itself.

The program then asks the user to enter the number of grades that will be keyed in and stores the value

that is entered in the variable

. A loop is then set up that will be executed for

each grade. The first part of the loop prompts the user to enter in the grade. The value that is entered

is stored in the variable called, appropriately enough,

.

The value of

 is then added into

, after which a test is made to see if it is a

failing test grade. If it is, the value of

 is incremented by 1. The entire loop is then

repeated for the next grade in the list.

When all of the grades have been entered and totaled, the program then calculates the grade average.

On impulse, it seems that a statement such as

**Click here to view code image**

would do the trick. However, recall that if the preceding statement were used, the decimal portion of

the result of the division would be lost. This is because an integer division would be performed

because _both_ the numerator and the denominator of the division operation are integers.

Two different solutions are possible for this problem. One is to declare either

or

 to be of type

. This then guarantees that the division is carried out without

the loss of the decimal places. The only problem with this approach is that the variables

 and

 are used by the program to store only integer values.

Declaring either of them to be of type

 only obscures their use in the program and is generally

not a very clean way of doing things.

The other solution, as used by the program, is to actually _convert_ the value of one of the variables to a

floating-point value for the purposes of the calculation. The type cast operator (

) is used to

convert the value of the variable

 to type

 for purposes of evaluation of the

expression. Because the value of

 is cast into a floating-point value _before_ the division

takes place, the division is treated as the division of a floating value by an integer. Because one of the

operands is now a floating-point value, the division operation is carried out as a floating-point

operation. This means, of course, that you obtain those decimal places that you want in the average.

After the average has been calculated, it is displayed at the terminal to two decimal places of

accuracy. If a decimal point followed by a number (known collectively as a _precision modifier_) is

placed directly before the format character  (or ) in a

 format string, the corresponding

value is displayed to the specified number of decimal places, rounded. So in Program 5.2, the

precision modifier

 is used to cause the value of

 to be displayed to two decimal places.

After the program has displayed the number of failing grades, execution of the program is complete.

Note that if the user of the program enters 0 as the number of test grades to be recorded, the program

will generate some odd results, like NaN (Not a Number) or something else; it will vary by system

however, depending on how your computer deals with division by 0. You may wonder why someone

would bother running a program to record test scores if there are no test scores to enter, but this is the

type of possible error-checking you can add to your program.

**The **`if-else`** Construct**

If someone asks you whether a particular number is even or odd, you most likely make the

determination by examining the last digit of the number. If this digit is either 0, 2, 4, 6, or 8, you

readily state that the number is even. Otherwise, you claim that the number is odd.

An easier way for a computer to determine whether a particular number is even or odd is affected not

by examining the last digit of the number to see if it is 0, 2, 4, 6, or 8, but by simply determining

whether the number is evenly divisible by 2. If it is, the number is even; else it is odd.

You have already seen how the modulus operator  is used to compute the remainder of one integer

divided by another. This makes it the perfect operator to use in determining whether an integer is

evenly divisible by 2. If the remainder after division by 2 is zero, it is even; else it is odd.

Look at Program 5.3—a program that determines whether an integer value typed in by the user is even

or odd and that displays an appropriate message at the terminal.

```
Program 5.3 Determining if a Number Is Even or Odd
```

**Click here to view code image**

```
Program 5.3 Output
```

**Click here to view code image**

```
2455
Program 5.3 Output (Rerun)
```

**Click here to view code image**

```
1210
```

After the number is typed in, the remainder after division by 2 is calculated. The first

 statement

tests the value of this remainder to see if it is equal to zero. If it is, the message “The number is even”

is displayed.

The second

 statement tests the remainder to see if it’s _not_ equal to zero and, if that’s the case,

displays a message stating that the number is odd.

The fact is that whenever the first

 statement succeeds, the second one must fail, and vice versa.

Recall from the discussions of even/odd numbers at the beginning of this section that if the number is

evenly divisible by 2, it is even; _else_ it is odd.

When writing programs, this “else” concept is so frequently required that almost all modern

programming languages provide a special construct to handle this situation. In C, this is known as the

 construct and the general format is as follows:

```
expression
program statement 1
program statement 2
```

The

 is actually just an extension of the general format of the

 statement. If the result of

the evaluation of `expression` is TRUE, `program statement 1`, which immediately follows,

is executed; otherwise, `program statement 2` is executed. In either case, either `program`

`statement 1` or `program statement 2` is executed, but not both.

You can incorporate the

 statement into Program 5.3, replacing the two

 statements with

a single

 statement. The use of this new program construct actually helps to reduce the

program’s complexity and also improves its readability, as shown in Program 5.4.

```
Program 5.4 Revising the Program to Determine if a Number Is Even or Odd
```

**Click here to view code image**

```
Program 5.4 Output
```

**Click here to view code image**

```
1234
Program 5.4 Output (Rerun)
```

**Click here to view code image**

```
6551
```

Remember that the double equal sign

 is the equality test and the single equal sign is the assignment

operator. It can lead to lots of headaches if you forget this and inadvertently use the assignment

operator inside the

 statement.

**Compound Relational Tests**

The

 statements that you’ve used so far in this chapter set up simple relational tests between two

numbers. In Program 5.1, you compared the value of

 against , whereas in Program 5.2, you

compared the value of

 against

. Sometimes, it becomes desirable, if not necessary, to set

up more sophisticated tests. Suppose, for example, that in Program 5.2 you want to count not the

number of failing grades, but instead the number of grades that are between 70 and 79, inclusive. In

such a case, you do not merely want to compare the value of

 against one limit, but against the

two limits 70 and 79 to make certain that it falls within the specified range.

The C language provides the mechanisms necessary to perform these types of compound relational

tests. A _compound relational test_ is simply one or more simple relational tests joined by either the

_logical AND_ or the _logical OR_ operator. These operators are represented by the character pairs

and

 (two vertical bar characters), respectively. As an example, the C statement

**Click here to view code image**

increments the value of

 only if the value of

 is greater than or equal to

_and_ less than or equal to

. In a like manner, the statement

**Click here to view code image**

causes execution of the

 statement if

 is less than  _or_ greater than

.

The compound operators can be used to form extremely complex expressions in C. The C language

grants the programmer ultimate flexibility in forming expressions. This flexibility is a capability that

is often abused. Simpler expressions are almost always easier to read and debug.

When forming compound relational expressions, liberally use parentheses to aid readability of the

expression and to avoid getting into trouble because of a mistaken assumption about the precedence of

the operators in the expression. You can also use blank spaces to aid in the expression’s readability.

An extra blank space around the

 and

 operators visually sets these operators apart from the

expressions that are being joined by these operators.

To illustrate the use of a compound relational test in an actual program example, write a program that

tests to see whether a year is a leap year. A year is a leap year if it is evenly divisible by 4. What you

might not realize, however, is that a year that is divisible by 100 is _not_ a leap year unless it also is

divisible by 400.

Try to think how you would go about setting up a test for such a condition. First, you could compute

the remainders of the year after division by 4, 100, and 400, and assign these values to appropriately

named variables, such as

,

, and

, respectively. Then, you could proceed

to test these remainders to determine if the desired criteria for a leap year are met.

If you rephrase the previous definition of a leap year, you can say that a year is a leap year if it is

evenly divisible by 4 and not by 100 or if it is evenly divisible by 400. Stop for a moment to reflect

on this last sentence and to verify to yourself that it is equivalent to our previously stated definition.

Now that you have reformulated our definition in these terms, it becomes a relatively straightforward

task to translate it into a program statement as follows:

**Click here to view code image**

The parentheses around the subexpression

are not required because that is how the expression will be evaluated anyway.

If you add a few statements in front of this test to declare your variables and to enable the user to key

in the year from the terminal, you end up with a program that determines if a year is a leap year, as

shown in Program 5.5.

```
Program 5.5 Determining if a Year Is a Leap Year
```

**Click here to view code image**

```
Program 5.5 Output
```

**Click here to view code image**

```
1955
Program 5.5 Output (Rerun)
```

**Click here to view code image**

```
2000
Program 5.5 Output (Second Rerun)
```

**Click here to view code image**

```
1800
```

The previous examples show a year that was not a leap year because it wasn’t evenly divisible by 4

(1955), a year that was a leap year because it was evenly divisible by 400 (2000), and a year that

wasn’t a leap year because it was evenly divisible by 100 but not by 400 (1800). To complete the run

of test cases, you should also try a year that is evenly divisible by 4 but not by 100. This is left as an

exercise for you.

As mentioned previously, C gives you a tremendous amount of flexibility in forming expressions. For

instance, in the preceding program, you did not have to calculate the intermediate results

,

, and

you could have performed the calculation directly inside the

 statement

as follows:

**Click here to view code image**

The use of blank spaces to set off the various operators still makes the preceding expression

readable. If you decide to ignore adding blanks and remove the unnecessary set of parentheses, you

end up with an expression that looks like this:

**Click here to view code image**

This expression is perfectly valid and (believe it or not) executes identically to the expression shown

immediately prior. Obviously, those extra blanks go a long way toward aiding understanding of

complex expressions.

**Nested **`if`** Statements**

In the general format of the

 statement, remember that if the result of evaluating the expression

inside the parentheses is TRUE, the statement that immediately follows is executed. It is perfectly

valid that this program statement be another

 statement, as in the following statement:

**Click here to view code image**

If the value of

 is , the following statement is executed, which is another

statement. This

 statement compares the value of

 against

. If the two values

are equal, the message “Your Move” is displayed at the terminal. Therefore, the

 statement is

executed only if

 equals  _and_

 equals

. In fact, this statement

could have been equivalently formulated using compound relationals as follows:

**Click here to view code image**

A more practical example of “nested”

 statements is if you added an

 clause to the previous

example, as follows:

**Click here to view code image**

Execution of this statement proceeds as described previously. However, if

 equals

and the value of

 is not equal to

, then the

 clause is executed. This

displays the message “My Move” at the terminal. If

 does not equal , the entire

statement that follows, including its associated

 clause, is skipped.

Notice how the

 clause is associated with the

 statement that tests the value of

, and not with the

 statement that tests the value of

. The general

rule is that an

 clause is always associated with the last

 statement that does not contain an

.

You can go one step further and add an

 clause to the outermost

 statement in the preceding

example. This

 clause is executed if the value of

 is not .

**Click here to view code image**

The proper use of indentation goes a long way toward aiding your understanding of the logic of

complex statements.

Of course, even if you use indentation to indicate the way you think a statement will be interpreted in

the C language, it might not always coincide with the way that the compiler actually interprets the

statement. For instance, removing the first

 clause from the previous example

**Click here to view code image**

does _not_ result in the statement being interpreted as indicated by its format. Instead, this statement is

interpreted as

**Click here to view code image**

because the

 clause is associated with the last un-elsed

. You can use braces to force a

different association in those cases in which an innermost

 does not contain an

, but an outer

 does. The braces have the effect of “closing off” the

 statement. Thus,

**Click here to view code image**

achieves the desired effect, with the message “The game is over” being displayed if the value of

 is not .

**The **`else if`** Construct**

You’ve seen how the

 statement comes into play when you have a test against two possible

conditions—either the number is even, else it is odd; either the year is a leap year, else it is not.

However, programming decisions that you have to make are not always so black-and-white. Consider

the task of writing a program that displays `−` if a number typed in by a user is less than zero,  if the

number typed in is equal to zero, and  if the number is greater than zero. (This is actually an

implementation of what is commonly called the _sign_ function.) Obviously, you must make three tests

in this case—to determine if the number that is keyed in is negative, zero, or positive. Our simple

 construct does not work. Of course, in this case, you could always resort to three separate

 statements, but this solution does not always work in general—especially if the tests that are made

are not mutually exclusive.

You can handle the situation just described by adding an

 statement to your

 clause. Because

the statement that followed an

 can be any valid C program statement, it seems logical that it can

be another

. Thus, in the general case, you could write

```
expression 1
program statement 1
expression 2
program statement 2
program statement 3
```

which effectively extends the

 statement from a two-valued logic decision to a three-valued logic

decision. You can continue to add

 statements to the

 clauses, in the manner just shown, to

effectively extend the decision to an _n_-valued logic decision.

The preceding construct is so frequently used that it is generally referred to as an

 construct

and is usually formatted differently from that shown previously as

```
expression 1
program statement 1
expression 2
program statement 2
program statement 3
```

This latter method of formatting improves the readability of the statement and makes it clearer that a

three-way decision is being made.

Program 5.6 illustrates the use of the

 construct by implementing the sign function discussed

earlier.

```
Program 5.6 Implementing the Sign Function
```

**Click here to view code image**

```
Program 5.6 Output
```

**Click here to view code image**

```
1121
Program 5.6 Output (Rerun)
```

**Click here to view code image**

```
-158
Program 5.6 Output (Second Rerun)
```

**Click here to view code image**

```
0
```

If the number that is entered is less than zero,

 is assigned the value `−`; if the number is equal

to zero,

 is assigned the value ; otherwise, the number must be greater than zero, so

 is

assigned the value .

Program 5.7 analyzes a character that is typed in from the terminal and classifies it as either an

alphabetic character (_a–z_ or _A–Z_), a digit (_0–9_), or a special character (anything else). To read a

single character from the terminal, the format characters

 are used in the

 call.

```
Program 5.7 Categorizing a Single Character Entered at the Terminal
```

**Click here to view code image**

```
Program 5.7 Output
```

**Click here to view code image**

```
&
Program 5.7 Output (Rerun)
```

**Click here to view code image**

```
8
Program 5.7 Output (Second Rerun)
```

**Click here to view code image**

```
B
```

The first test that is made after the character is read in determines whether the

 variable  is an

alphabetic character. This is done by testing if the character is either a lowercase letter or an

uppercase letter. The former test is made by the expression

which is TRUE if  is within the range of characters

 through

; that is, if  is a lowercase

letter. The latter test is made by the expression

which is TRUE if  is within the range of characters

 through

; that is, if  is an uppercase

letter. These tests work on all computer systems that store characters inside the machine in a format

known as ASCII format.1

1. _It’s better to use routines in the standard library called_

_and_

_and avoid the internal representation_

_issue entirely. To do that, you need to include the line_

_in your program. However, we’ve put this_

_here for illustrative purposes only._

If the variable  is an alphabetic character, the first

 test succeeds and the message

 is displayed. If the test fails, the

 clause is executed. This

clause determines if the character is a digit. Note that this test compares the character  against the

_characters_

 and

 and _not_ the _integers_ 0 and 9. This is because a character was read in from

the terminal, and the characters

 to

 are not the same as the numbers 0–9. In fact, on a

computer system that uses the ASCII format mentioned previously, the character

 is actually

represented internally as the number 48, the character

 as the number 49, and so on.

If  is a digit character, the phrase

 is displayed. Otherwise, if  is not alphabetic

and is not a digit, the final

 clause is executed and displays the phrase “It’s a special character.”

Execution of the program is then complete.

You should note that even though

 is used here to read just a single character, the Enter (or

Return) key must still be pressed after the character is typed to send the input to the program. In

general, whenever you’re reading data from the terminal, the program doesn’t see any of the data

typed on the line until the Enter key is pressed.

For your next example, suppose you want to write a program that allows the user to type in simple

expressions of the form

The program evaluates the expression and displays the results at the terminal, to two decimal places

of accuracy. The operators that you want to have recognized are the normal operators for addition,

subtraction, multiplication, and division. Program 5.8 makes use of a large

 statement with many

 clauses to determine which operation is to be performed.

```
Program 5.8 Evaluating Simple Expressions
```

**Click here to view code image**

```
Program 5.8 Output
```

**Click here to view code image**

```
123.5 + 59.3
Program 5.8 Output (Rerun)
```

**Click here to view code image**

```
198.7 / 26
Program 5.8 Output (Second Rerun)
```

**Click here to view code image**

```
89.3 * 2.5
```

The

 call specifies that three values are to be read into the variables

,

, and

. A floating value can be read in with the

 format characters, the same

characters used for the output of floating values. This is the format used to read in the value of the

variable

, which is the first operand of your expression.

Next, you want to read in the operator. Because the operator is a character (

,

,

, or

)

and not a number, you read it into the character variable

. The

 format characters tell

the system to read in the next character from the terminal. The blank spaces inside the format string

indicate that an arbitrary number of blank spaces are to be permitted on the input. This enables you to

separate the operands from the operator with blank spaces when you type in these values. If you had

specified the format string

 instead, no spaces would have been permitted after typing in

the first number and before typing in the operator. This is because when the

 function is

reading a character with the

 format characters, the next character on the input, _even if it is a blank_

_space_, is the character that is read. However, it should be noted that, in general, the

function _always_ ignores leading spaces when it is reading in either a decimal or floating-point

number. Therefore, the format string

 would have worked just as well in the preceding

program.

After the second operand has been keyed in and stored in the variable

, the program

proceeds to test the value of

 against the four permissible operators. When a correct

match is made, the corresponding

 statement is executed to display the results of the

calculation. Execution of the program is then complete.

A few words about program thoroughness are in order at this point. While the preceding program

does accomplish the task that it was set to perform, the program is not really complete because it does

not account for mistakes made by the user. For example, what happens if the user types in a  for the

operator by mistake? The program simply “falls through” the

 statement and no messages ever

appear at the terminal to alert the user that he incorrectly typed in his expression.

Another case that is overlooked is when the user types in a division operation with zero as the

divisor. You know by now that you should never attempt to divide a number by zero in C. The

program should check for this case.

Trying to predict the ways that a program can fail or produce unwanted results and then taking

preventive measures to account for such situations is a necessary part of producing good, reliable

programs. Running a sufficient number of test cases against a program often points the finger to

portions of the program that do not account for certain cases. But it goes further than that. It must

become a matter of self-discipline while coding a program to always say “What would happen if ...”

and to insert the necessary program statements to handle the situation properly.

Program 5.8A, a modified version of Program 5.8, accounts for division by zero and the keying in of

an unknown operator.

```
Program 5.8A Revising the Program to Evaluate Simple Expressions
```

**Click here to view code image**

```
Program 5.8A Output
```

**Click here to view code image**

```
123.5 + 59.3
Program 5.8A Output (Rerun)
```

**Click here to view code image**

```
198.7 / 0
Program 5.8A Output (Second Rerun)
```

**Click here to view code image**

```
125 $ 28
```

When the operator that is typed in is the slash, for division, another test is made to determine if

 is . If it is, an appropriate message is displayed at the terminal. Otherwise, the division

operation is carried out and the results are displayed. Pay careful attention to the nesting of the

statements and the associated

 clauses in this case.

The

 clause at the end of the program catches any “fall throughs.” Therefore, any value of

 that does not match any of the four characters tested causes this

 clause to be

executed, resulting in the display of “Unknown operator.”

**The **`switch`** Statement**

The type of

 statement chain that you encountered in the last program example—in which

the value of a variable is successively compared against different values—is so commonly used when

developing programs that a special program statement exists in the C language for performing

precisely this function. The name of the statement is the

 statement, and its general format is

**Click here to view code image**

```
expression
value1
program statement
program statement
value2
program statement
program statement
valuen
program statement
program statement
program statement
program statement
```

The `expression` enclosed within parentheses is successively compared against the values

`value1`, `value2`_, ...,_`valuen`, which must be simple constants or constant expressions. If a case is

found whose value is equal to the value of `expression`, the program statements that follow the

case are executed. Note that when more than one such program statement is included, they do _not_ have

to be enclosed within braces.

The

 statement signals the end of a particular case and causes execution of the

statement to be terminated. Remember to include the

 statement at the end of every case.

Forgetting to do so for a particular case causes program execution to continue into the next case

whenever that case gets executed.

The special optional case called

 is executed if the value of `expression` does not match

any of the case values. This is conceptually equivalent to the “fall through”

 that you used in the

previous example. In fact, the general form of the

 statement can be equivalently expressed

as an

 statement as follows:

**Click here to view code image**

```
expression
value1
program statement
program statement
expression
value2
program statement
program statement
expression
valuen
program statement
program statement
program statement
program statement
```

Bearing this mind, you can translate the big

 statement from Program 5.8A into an equivalent

 statement, as shown in Program 5.9.

```
Program 5.9 Revising the Program to Evaluate Simple Expressions, Version 2
```

**Click here to view code image**

```
Program 5.9 Output
```

**Click here to view code image**

```
178.99 - 326.8
```

After the expression has been read in, the value of

 is successively compared against the

values as specified by each case. When a match is found, the statements contained inside the case are

executed. The

 statement then sends execution out of the

 statement, where execution

of the program is complete. If none of the cases match the value of

, the

 case,

which displays

 is executed.

The

 statement in the

 case is actually unnecessary in the preceding program

because no statements follow this case inside the

. Nevertheless, it is a good programming

habit to remember to include the

 at the end of every case.

When writing a

 statement, bear in mind that no two case values can be the same. However,

you can associate more than one case value with a particular set of program statements. This is done

simply by listing the multiple case values (with the keyword

 before the value and the colon

after the value in each case) before the common statements that are to be executed. As an example, in

the following

 statement, the

 statement, which multiples

 by

, is

executed if

 is equal to an asterisk or to the lowercase letter .

**Click here to view code image**

**Boolean Variables**

Many new programmers soon find themselves with the task of having to write a program to generate a

table of _prime numbers_. To refresh your memory, a positive integer _p_ is a prime number if it is not

evenly divisible by any other integers, other than 1 and itself. The first prime integer is defined to be

2. The next prime is 3, because it is not evenly divisible by any integers other than 1 and 3, and 4 is

_not_ prime because it _is_ evenly divisible by 2.

There are several approaches that you can take to generate a table of prime numbers. If you have the

task of generating all prime numbers up to 50, for example, the most straightforward (and simplest)

algorithm to generate such a table is simply to test each integer _p_ for divisibility by all integers from 2

through `−`. If any such integer is evenly divided by _p_, then _p_ is not prime; otherwise, it is a prime

number. Program 5.10 illustrates the program to generate a table of prime numbers.

```
Program 5.10 Generating a Table of Prime Numbers
```

**Click here to view code image**

```
Program 5.10 Output
```

**Click here to view code image**

Several points are worth noting about the program in Program 5.10. The outermost

 statement sets

up a loop to cycle through the integers 2 through 50. The loop variable  represents the value you are

currently testing to see if it is prime. The first statement in the loop assigns the value  to the variable

. The use of this variable will become apparent shortly.

A second loop is set up to divide  by the integers from  through `−`. Inside the loop, a test is made

to see if the remainder of  divided by  is . If it is, you know that  cannot be prime because an

integer other than 1 and itself can evenly divide it. To signal that  is no longer a candidate as a prime

number, the value of the variable

 is set equal to .

When the innermost loop finishes execution, the value of

 is tested. If its value is not equal

to zero, no integer was found that evenly divides ; therefore,  must be a prime number, and its

value is displayed.

You might have noticed that the variable

 takes on either the value  or , and no other

values. That’s why you declared it to be a

 variable. Its value is  as long as  still qualifies

as a prime number. But as soon as a single even divisor is found, its value is set to  to indicate that

no longer satisfies the criteria for being prime. Often, variables that are used in such a manner are

referred to as _flags_. A flag typically assumes only one of two different values. Furthermore, the value

of a flag is usually tested at least once in the program to see if it is “on” (TRUE) or “off” (FALSE),

and some particular action is taken based upon the results of the test.

In C, the notion of a flag being TRUE or FALSE is most naturally translated into the values  and ,

respectively. So in the Program 5.10, when you set the value of

 to  inside the loop, you

are effectively setting it as TRUE to indicate that  “is prime.” If during the course of execution of the

inner

 loop an even divisor is found, the value of

 is set to FALSE to indicate that  no

longer “is prime.”

It is no coincidence that the value  is typically used to represent the TRUE or “on” state and  to

represent the FALSE or “off” state. This representation corresponds to the notion of a single bit inside

a computer. When the bit is “on,” its value is ; when it is “off,” its value is . But in C, there is an

even more convincing argument in favor of these logic values. It has to do with the way the C

language treats the concept of TRUE and FALSE.

Recall from the beginning of this chapter that if the conditions specified inside the

 statement are

“satisfied,” the program statement that immediately follows executes. But what exactly does

“satisfied” mean? In the C language, satisfied means nonzero, and nothing more. So the statement

**Click here to view code image**

results in execution of the

 statement because the condition in the

 statement (in this

case, simply the value

) is nonzero and, therefore, is satisfied.

In each of the programs in this chapter, the notions of “nonzero means satisfied” and “zero means not

satisfied” are used. This is because whenever a relational expression is evaluated in C, it is given the

value  if the expression is satisfied and  if the expression is not satisfied. So evaluation of the

statement

actually proceeds as follows:

**1.** The relational expression

 is evaluated. If the condition is satisfied, that is, if

 is less than zero, the value of the expression is ; otherwise, its value is .

**2.** The

 statement tests the result of the expression evaluation. If the result is nonzero, the

statement that immediately follows is executed; otherwise, the statement is skipped.

The preceding discussion also applies to evaluation of conditions inside the

,

, and

statements. Evaluation of compound relational expressions such as in the statement

**Click here to view code image**

also proceeds as outlined previously. If both specified conditions are valid, the result is ; but if

either condition is not valid, the result of the evaluation is . The results of the evaluation are then

checked. If the result is , the

 loop terminates; otherwise it continues.

Returning to Program 5.10 and the notion of flags, it is perfectly valid in C to test if the value of a flag

is TRUE by an expression such as

rather than with the equivalent expression

To easily test if the value of a flag is FALSE, you can use the _logical negation_ operator, . In the

expression

the logical negation operator is used to test if the value of

 is FALSE (read this statement as

“if not

”). In general, an expression such as

```
expression
```

negates the logical value of `expression`. So if `expression` is zero, the logical negation

operator produces a . And if the result of the evaluation of `expression` is nonzero, the negation

operator yields a .

The logical negation operator can be used to easily “flip” the value of a flag, such as in the

expression

As you might expect, this operator has the same precedence as the unary minus operator, which means

that it has higher precedence than all binary arithmetic operators and all relational operators. So to

test if the value of a variable  is not less than the value of a variable , such as in

the parentheses are required to ensure proper evaluation of the expression. Of course, you could have

equivalently expressed the previous expression as

In Chapter 3, “Variables, Data Types, and Arithmetic Expressions,” you learned about some special

values that are defined in the language which you can use when working with Boolean values. These

are the type

, and the values

 and

. To use these, you need to include the header

file

 inside your program. Program 5.10A is a rewrite of Program 5.10, which takes

advantage of this data type and values.

```
Program 5.10A Revising the Program to Generate a Table of Prime Numbers
```

**Click here to view code image**

```
Program 5.10A Output
```

**Click here to view code image**

As you can see, by including

 in your program, you can declare variables to be of

type

 instead of

. This is strictly for cosmetic purposes because the former is easier to

read and type than the latter, and it fits in more with the style of the other basic C data types, such as

,

, and

.

**The Conditional Operator**

Perhaps the most unusual operator in the C language is one called the _conditional_ operator. Unlike all

other operators in C—which are either unary or binary operators—the conditional operator is a

_ternary_ operator; that is, it takes three operands. The two symbols that are used to denote this

operator are the question mark () and the colon (). The first operand is placed before the , the

second between the  and the , and the third after the .

The general format of the conditional operator is

**Click here to view code image**

```
condition
expression1
expression2
```

where `condition` is an expression, usually a relational expression, that is evaluated first whenever

the conditional operator is encountered. If the result of the evaluation of `condition` is TRUE (that

is, nonzero), then `expression1` is evaluated and the result of the evaluation becomes the result of

the operation. If `condition` evaluates FALSE (that is, zero), then `expression2` is evaluated and

its result becomes the result of the operation.

The conditional operator is most often used to assign one of two values to a variable depending upon

some condition. For example, suppose you have an integer variable  and another integer variable .

If you want to assign `−` to  if  were less than

, and the value of 2 to  otherwise, the

following statement could be written:

The condition

 is first tested when the preceding statement is executed. Parentheses are

generally placed around the condition expression to aid in the statement’s readability. This is usually

not required because the precedence of the conditional operator is very low—lower, in fact, than all

other operators besides the assignment operators and the comma operator.

If the value of  is less than zero, the expression immediately following the  is evaluated. This

expression is simply the constant integer value `−`, which is assigned to the variable  if  is less

than zero.

If the value of  is not less than zero, the expression immediately following the  is evaluated and

assigned to . So if  is greater than or equal to zero, the value of

, or

, is assigned to .

As another example of the use of the conditional operator, the following statement assigns to the

variable

 the maximum of  and :

If the expression that is used after the  (the “else” part) consists of another conditional operator, you

can achieve the effects of an “else if” clause. For example, the _sign_ function that was implemented in

Program 5.6 can be written in one program line using two conditional operators as follows:

**Click here to view code image**

If

 is less than zero,

 is assigned the value `−`; else if

 is equal to zero,

is assigned the value ; else it is assigned the value . The parentheses around the “else” part of the

preceding expression are actually unnecessary. This is because the conditional operator associates

from right to left, meaning that multiple uses of this operator in a single expression, such as in

group from right to left and, therefore, are evaluated as

It is not necessary that the conditional operator be used on the right-hand side of an assignment—it

can be used in any situation in which an expression could be used. This means that you could display

the sign of the variable

, without first assigning it to a variable, using a

 statement

as shown:

**Click here to view code image**

The conditional operator is very handy when writing preprocessor _macros_ in C. This is seen in detail

in Chapter 12, “The Preprocessor.”

This concludes the discussions on making decisions. In Chapter 6, “Working with Arrays,” you get

your first look at more sophisticated data types. The _array_ is a powerful concept that will find its

way into many programs that you will develop in C. Before moving on, test your understanding of the

material covered in this chapter by completing the following exercises.

**Exercises**

**1.** Type in and run the 12 programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text. Try experimenting with

each program by keying in values other than those shown.

**2.** Write a program that asks the user to type in two integer values at the terminal. Test these two

numbers to determine if the first is evenly divisible by the second, and then display an

appropriate message at the terminal.

**3.** Write a program that accepts two integer values typed in by the user. Display the result of

dividing the first integer by the second, to three-decimal-place accuracy. Remember to have the

program check for division by zero.

**4.** Write a program that acts as a simple “printing” calculator. The program should allow the user

to type in expressions of the form

The following operators should be recognized by the program:

The  operator tells the program to set the “accumulator” to the typed-in number. The

operator tells the program that execution is to end. The arithmetic operations are performed on

the contents of the accumulator with the number that was keyed in acting as the second operand.

The following is a “sample run” showing how the program should operate:

**Click here to view code image**

```
10 S
2 /
55 -
100.25 S
4 *
0 E
```

Make certain that the program detects division by zero and also checks for unknown operators.

**5.** You developed Program 4.9 to reverse the digits of an integer typed in from the terminal.

However, this program does not function well if you type in a negative number. Find out what

happens in such a case and then modify the program so that negative numbers are correctly

handled. For example, if the number −8645 is typed in, the output of the program should be

5468−.

**6.** Write a program that takes an integer keyed in from the terminal and extracts and displays each

digit of the integer in English. So, if the user types in 932, the program should display

Remember to display “zero” if the user types in just a 0. (_Note:_ This exercise is a hard one!)

**7.**Program 5.10 has several inefficiencies. One inefficiency results from checking even numbers.

Because it is obvious that any even number greater than 2 cannot be prime, the program could

simply skip all even numbers as possible primes _and_ as possible divisors. The inner

 loop

is also inefficient because the value of  is _always_ divided by all values of  from 2 through

`−`. This inefficiency could be avoided by adding a test for the value of

 in the

conditions of the

 loop. In this manner, the

 loop could be set up to continue as long as

no divisor was found and the value of  was less than . Modify Program 5.10 to incorporate

these two changes. Then run the program to verify its operation. (_Note:_ In Chapter 6, you

discover even more efficient ways of generating prime numbers.)

## 6. Working with Arrays

The C language provides a capability that enables you to define a set of ordered data items known as

an array. This chapter describes how arrays can be defined and manipulated. In later chapters, you

learn more about arrays to illustrate how well they work together with program functions, structures,

character strings, and pointers. But before you get to those topics, you first need to cover the basics of

arrays, including

 Setting up simple arrays

 Initializing arrays

 Working with character arrays

 Using the

 keyword

 Implementing multidimensional arrays

 Creating variable-length arrays

Suppose you have a set of

 that you want to read into the computer, and suppose that you

want to perform some operations on these

, such as rank them in ascending order, compute

their average, or find their median. In Program 5.2, you were able to calculate the average of a set of

 by simply adding each grade into a cumulative total as each grade was entered. However, if

you want to rank the

 into ascending order, for example, you need to do something further. If

you think about the process of ranking a set of

, you quickly realize that you cannot perform

such an operation until each and every grade has been entered. Therefore, using the techniques

described previously, you would read in each grade and store it into a unique variable, perhaps with

a sequence of statements such as the following:

After the

 have been entered, you can then proceed to rank them. This can be done by setting

up a series of

 statements to compare each of the values to determine the smallest grade, the next

smallest grade, and so on, until the maximum grade has been determined. If you sit down and try to

write a program to perform precisely this task, you soon realize that for any reasonably sized list of

 (where reasonably sized is probably only about 10), the resulting program is quite large and

complex. All is not lost, however, as this is one instance in which the array comes to the rescue.

**Defining an Array**

You can define a variable called

, which represents not a _single_ value of a grade, but an

entire _set of grades_. Each element of the set can then be referenced by means of a number called an

_index_ number or _subscript_. Whereas in mathematics a subscripted variable, _xi_, refers to the _i_th

element _x_ in a set, in C the equivalent notation is as follows:

So the expression

(read as “grades sub 5”) refers to element number 5 in the array called

. Array elements

begin with the number zero, so

actually refers to the first element of the array. (For this reason, it is easier to think of it as referring to

element number zero, rather than as referring to the first element.)

An individual array element can be used anywhere that a normal variable can be used. For example,

you can assign an array value to another variable with a statement such as the following:

This statement takes the value contained in

 and assigns it to . More generally, if  is

declared to be an integer variable, the statement

takes the value contained in element number  of the

 array and assigns it to . So if  is

equal to  when the preceding statement is executed, the value of

 is assigned to .

A value can be stored in an element of an array simply by specifying the array element on the left side

of an equal sign. In the statement

the value

 is stored in element number

 of the

 array. The statement

has the effect of storing the value of  in

.

The capability to represent a collection of related data items by a single array enables you to develop

concise and efficient programs. For example, you can easily sequence through the elements in the

array by varying the value of a variable that is used as a subscript in the array. So the

 loop

**Click here to view code image**

sequences through the first 100 elements of the array

 (elements  through

) and adds the

value of each grade into

. When the

 loop is finished, the variable

 then contains the total

of the first 100 values of the

 array (assuming

 was set to zero before the loop was

entered).

When working with arrays, remember that the first element of an array is indexed by zero, and the last

element is indexed by the number of elements in the array minus one.

In addition to integer constants, integer-valued expressions can also be used inside the brackets to

reference a particular element of an array. So if

 and

 are defined as integer variables, the

statement

**Click here to view code image**

assigns the value indexed to the variable

 by evaluating the expression

. If

 is equal to  and

 is equal to , the value of

 is

assigned to

. In addition, if

 is equal to  and

 is equal to

, the value of

 is also referenced because you know that an integer division of 11 by 2 gives

the result of 5.

Just as with variables, arrays must also be declared before they are used. The declaration of an array

involves declaring the type of element that will be contained in the array—such as

,

, or

—as well as the maximum number of elements that will be stored inside the array. (The C

compiler needs this latter information to determine how much of its memory space to reserve for the

particular array.)

As an example, the declaration

declares

 to be an array containing 100 integer elements. Valid references to this array can

be made by using subscripts from  through

. But be careful to use valid subscripts because C does

not do any checking of array bounds for you. So a reference to element number

 of array

, as previously declared, does not necessarily cause an error but does most likely cause

unwanted, if not unpredictable, program results.

To declare an array called

 that contains 200 floating-point elements, the declaration

is used. This declaration causes enough space inside the computer’s memory to be reserved to contain

200 floating-point numbers. Similarly, the declaration

reserves enough space for an array called

 that could hold up to 10 integer numbers. You can

better conceptualize this reserved storage space by referring to Figure 6.1.

Figure 6.1 The array

 in memory.

The elements of arrays declared to be of type

,

, or

 can be manipulated in the same

fashion as ordinary variables. You can assign values to them, display their values, add to them,

subtract from them, and so on. So, if the following statements appear in a program, the array

would contain the numbers as shown in Figure 6.2.

Figure 6.2

 with some initialized elements.

**Click here to view code image**

The first assignment statement has the effect of storing the value

 in

. In a similar

fashion, the second and third assignment statements store `−`

 and

 into

 and

, respectively. The next statement adds the contents of

 (which is

) to

the contents of

 (which is

) and stores the result of

 in

. In the

following program statement,

—the value contained in

—is divided by 10 and the

result is stored in

. The last statement decrements the contents of

, which

has the effect of changing its value from `−`

 to `−`

.

The preceding program statements are incorporated into Program 6.1. The

 loop sequences

through each element of the array, displaying its value at the terminal in turn.

```
Program 6.1 Working with an Array
```

**Click here to view code image**

```
Program 6.1 Output
```

**Click here to view code image**

The variable

 assumes the

 through  as the last valid subscript of an array is

always one less than the number of elements (due to that zeroth element). Because you never assigned

 to five of the elements in the array—elements 1, 4, and 6 through 8—the

 that are

displayed for them are meaningless. You will probably see different values than what are displayed

here. For this reason, no assumption should ever be made as to the value of an uninitialized variable

or array element.

**Using Array Elements as Counters**

It’s now time to consider a slightly more practical example. Suppose you took a telephone survey to

discover how people felt about a particular television show and you asked each respondent to rate the

show on a scale from 1 to 10, inclusive. After interviewing 5,000 people, you accumulated a list of

5,000 numbers. Now, you want to analyze the results. One of the first pieces of data you want to

gather is a table showing the distribution of the ratings. In other words, you want to know how many

people rated the show a 1, how many rated it a 2, and so on up to 10.

Although not an impossible chore, it would be a bit tedious to go through each response and manually

count the number of responses in each rating category. In addition, if you have a response that could

be answered in more than 10 ways (consider the task of categorizing the age of the respondent), this

approach would be even more unreasonable. So, you want to develop a program to count the number

of responses for each rating. The first impulse might be to set up 10 different counters, called perhaps

 through

, and then to increment the appropriate counter each time the

corresponding rating was entered. But once again, if you are dealing with more than 10 possible

choices, this approach could become a bit tedious. And besides, an approach that uses an array

provides the vehicle for implementing a much cleaner solution, even in this case.

You can set up an array of counters called

, for example, and then you can

increment the corresponding counter as each response is entered. To conserve space in this book,

Program 6.2 assumes you are dealing with only 20 responses. In addition, it’s always good practice

to first get a program working on a smaller test case before proceeding with the full set of data

because problems that are discovered in the program are much easier to isolate and debug if the

amount of test data is small.

```
Program 6.2 Demonstrating an Array of Counters
```

**Click here to view code image**

```
Program 6.2 Output
```

**Click here to view code image**

```
6
5
8
3
9
6
5
7
15
5
5
1
7
4
10
5
5
6
8
9
```

The array

 is defined to contain 11 elements. A valid question you might ask is,

“If there are only 10 possible responses to the survey, why is the array defined to contain 11 elements

rather than 10?” The answer lies in the strategy for counting the responses in each particular rating

category. Because each response can be a number from 1 to 10, the program keeps track of the

responses for any one particular rating by simply incrementing the corresponding array element (after

first checking to make certain that the user entered a valid response between 1 and 10). For example,

if a rating of 5 is typed in, the value of

 is incremented by one. By

employing this technique, the total number of respondents who rated the TV show a 5 are contained in

.

The reason for 11 elements versus 10 should now be clear. Because the highest rating number is a 10,

you must set up your array to contain 11 elements to index

, remembering

that because of the zeroth element, the number of elements in an array is always one more than the

highest index number. Because no response can have a value of zero,

 is

never used. In fact, in the

 loops that initialize and display the contents of the array, note that the

variable  starts at , and thereby bypasses the initialization and display of

.

As a point of discussion, you could have developed your program to use an array containing precisely

10 elements. Then, when each response was keyed in by the user, you could have instead incremented

. This way,

 would have

contained the number of respondents who rated the show a 1,

 the number

who rated the show a 2, and so on. This is a perfectly fine approach. The only reason it was not used

is because storing the number of responses of value _n_ inside

`n` is a slightly

more straightforward approach.

**Generating Fibonacci Numbers**

Study Program 6.3, which generates a table of the first 15 _Fibonacci_ numbers, and try to predict its

output. What relationship exists between each number in the table?

```
Program 6.3 Generating Fibonacci Numbers
```

**Click here to view code image**

```
Program 6.3 Output
```

The first two Fibonacci numbers, called _F_0 and _F_1, are defined to be  and , respectively.

Thereafter, each successive Fibonacci number _F_i is defined to be the sum of the two preceding

Fibonacci numbers _F_i−2 and _F_i−1. So _F_2 is calculated by adding together the values of _F__0_ and _F_1. In the

preceding program, this corresponds directly to calculating

 by adding the values

 and

. This calculation is performed inside the

 loop, which

calculates the values of _F_2 through _F_14 (or, equivalently,

 through

).

Fibonacci numbers actually have many applications in the field of mathematics and in the study of

computer algorithms. The sequence of Fibonacci numbers historically originated from the “rabbits

problem”: If you start with a pair of rabbits and assume that each pair of rabbits produces a new pair

of rabbits each month, that each newly born pair of rabbits can produce offspring by the end of their

second month, and that rabbits never die, how many pairs of rabbits will you have after the end of one

year? The answer to this problem rests in the fact that at the end of the _n_th month, there will be a total

of _F_n+2 rabbits. Therefore, according to the table from Program 6.3, at the end of the twelfth month,

you will have a total of 377 pairs of rabbits.

**Using an Array to Generate Prime Numbers**

Now, it’s time to return to the prime number program that you developed in Chapter 5, “Making

Decisions,” and see how the use of an array can help you to develop a more efficient program. In

Program 5.10A, the criteria that you used for determining if a number was prime was to divide the

prime candidate by all successive integers from 2 up to the number −1. In exercise 7 in Chapter 5, you

noted two inefficiencies with this approach that could easily be corrected. But even with these

changes, the approach used is still not efficient. Although such questions of efficiency might not be

important when dealing with a table of prime numbers up to 50, these questions do become important,

for example, when you start thinking about generating a table of prime numbers up to 100,000.

An improved method for generating prime numbers involves the notion that a number is prime if it is

not evenly divisible by any other prime number. This stems from the fact that any nonprime integer

can be expressed as a multiple of prime factors. (For example, 20 has the prime factors 2, 2, and 5.)

You can use this added insight to develop a more efficient prime number program. The program can

test if a given integer is prime by determining if it is evenly divisible by any other previously

generated prime. By now the term “previously generated” should trigger in your mind the idea that an

array must be involved here. You can use an array to store each prime number as it is generated.

As a further optimization of the prime number generator program, it can be readily demonstrated that

any nonprime integer _n_ must have as one of its factors an integer that is less than or equal to the

square root of _n_. This means that it is only necessary to determine if a given integer is prime by

testing it for even divisibility against all prime factors up to the square root of the integer.

Program 6.4 incorporates the previous discussions into a program to generate all prime numbers up to

50.

```
Program 6.4 Revising the Program to Generate Prime Numbers, Version 2
```

**Click here to view code image**

```
Program 6.4 Output
```

**Click here to view code image**

The expression

is used in the innermost

 loop as a test to ensure that the value of  does not exceed the square

root of

. This test comes directly from the discussions in the previous paragraph. (You

might want to think about the math a bit.)

Program 6.4 starts by storing 2 and 3 as the first two primes in the array

. This array has

been defined to contain 50 elements, even though you obviously don’t need that many locations for

storing the prime numbers. The variable

 is initially set to , which is the next free slot

in the

 array. A

 loop is then set up to run through the odd integers from 5 to 50. After the

Boolean variable

 is set to

, another

 loop is entered. This loop successively

divides the value of  by all of the previously generated prime numbers that are stored in the array

. The index variable  starts at  because it is not necessary to test any values of  for

divisibility by

 (which is ). This is true because our program does not even consider

even numbers as possible primes. Inside the loop, a test is made to see if the value of  is evenly

divisible by

, and if it is, then

 is set

. The

 loop continues

execution so long as the value of

 is

_and_ the value of

 does not exceed

the square root of .

After exiting the

 loop, a test of the

 flag determines whether to store the value of  as

the next prime number inside the

 array.

After all values of  have been tried, the program displays each prime number that has been stored

inside the

 array. The value of the index variable  varies from  through

 because

 was always set pointing to the _next_ free slot in the

 array.

**Initializing Arrays**

Just as you can assign initial values to variables when they are declared, so can you assign initial

values to the elements of an array. This is done by simply listing the initial

 of the array,

starting from the first element. Values in the list are separated by commas and the entire list is

enclosed in a pair of braces.

The statement

**Click here to view code image**

declares an array called

 to contain five integer values and initializes each of these

elements to zero. In a similar fashion, the statement

**Click here to view code image**

sets the value of

 to ,

 to ,

 to , and so on.

Arrays of characters are initialized in a similar manner; thus the statement

**Click here to view code image**

defines the character array

 and initializes the five elements to the characters

,

,

,

, and

, respectively.

It is not necessary to completely initialize an entire array. If fewer initial values are specified, only an

equal number of elements are initialized. The remaining values in the array are set to zero. So the

declaration

**Click here to view code image**

initializes the first three values of

 to

,

, and

, and sets the

remaining 497 elements to zero.

By enclosing an element number in a pair of brackets, specific array elements can be initialized in any

order. For example,

**Click here to view code image**

initializes the

 array to the same values as shown in the previous example. And the

statements

**Click here to view code image**

define a 10-element array and initialize the last element to the value of

 (or to

), and the

first three elements to , , and , respectively.

Unfortunately,  C does not provide any shortcut mechanisms for initializing array elements. That is,

there is no way to specify a repeat count, so if it were desired to initially set all 500 values of

 to , all 500 would have to be explicitly spelled out. In such a case, it is better to

initialize the array inside the program using an appropriate

 loop.

Program 6.5 illustrates two types of array-initialization techniques.

```
Program 6.5 Initializing Arrays
```

**Click here to view code image**

```
Program 6.5 Output
```

**Click here to view code image**

In the declaration of the array

, the first five elements of the array are initialized to

the square of their element number (for example, element number  is set equal to 32 or 9). The first

 loop shows how this same type of initialization can be performed inside a loop. This loop sets

each of the elements  through  to the square of its element number. The second

 loop simply

runs through all 10 elements to display their values at the terminal.

**Character Arrays**

The purpose of Program 6.6 is to simply illustrate how a character array can be used. However, one

point is worthy of discussion. Can you spot it?

```
Program 6.6 Introducing Character Arrays
```

**Click here to view code image**

```
Program 6.6 Output
```

The most notable point in the preceding program is the declaration of the character array

.

There is no mention of the number of elements in the array. The C language allows you to define an

array without specifying the number of elements. If this is done, the size of the array is determined

automatically based on the number of initialization elements. Because Program 6.6 has six initial

values listed for the array

, the C language implicitly dimensions the array to six elements.

This approach works fine so long as you initialize every element in the array at the point that the array

is defined. If this is not to be the case, you must explicitly dimension the array.

In the case of using index numbers in the initialization list, as in

**Click here to view code image**

the largest index number specified sets the size of the array. In this case,

 is set to

contain 100 elements, based on the largest index value of

 that is specified.

**Base Conversion Using Arrays**

The next program further illustrates the use of integer and character arrays. The task is to develop a

program that converts a positive integer from its base 10 representation into its equivalent

representation in another base up to base 16. As inputs to the program, you specify the number to be

converted and also the base to which you want the number converted. The program then converts the

keyed-in number to the appropriate base and displays the result.

The first step in developing such a program is to devise an algorithm to convert a number from base

10 to another base. An algorithm to generate the digits of the converted number can be informally

stated as follows: A digit of the converted number is obtained by taking the modulo of the number by

the base. The number is then divided by the base, with any fractional remainder discarded, and the

process is repeated until the number reaches zero.

The outlined procedure generates the digits of the converted number starting from the rightmost digit.

See how this works in the following example. Suppose you want to convert the number 10 into base

2. Table 6.1 shows the steps that would be followed to arrive at the result.

**Table 6.1**** Converting an Integer from Base 10 to Base 2**

The result of converting 10 to base 2 is, therefore, seen to be 1010, reading the digits of the “Number

Modulo 2” column from the bottom to the top.

To write a program that performs the preceding conversion process, you must take a couple of things

into account. First, the fact that the algorithm generates the digits of the converted number in reverse

order is not very nice. You certainly can’t expect the user to read the result from right to left, or from

the bottom of the page upward. Therefore, you must correct this problem. Rather than simply

displaying each digit as it is generated, you can have the program store each digit inside an array.

Then, when you’ve finished converting the number, you can display the contents of the array in the

correct order.

Second, you must realize that you specified for the program to handle conversion of numbers into

bases up to 16. This means that any digits of the converted number that are between 10 and 15 must be

displayed using the corresponding letters, A through F. This is where our character array enters the

picture.

Examine Program 6.7 to see how these two issues are handled. This program also introduces the type

qualifier

, which is used for variables whose value does not change in a program.

```
Program 6.7 Converting a Positive Integer to Another Base
```

**Click here to view code image**

```
Program 6.7 Output
```

**Click here to view code image**

```
10
2
Program 6.7 Output (Rerun)
```

**Click here to view code image**

```
128362
16
```

**The **`const`** Qualifier**

The compiler allows you to associate the

 qualifier with variables whose values will not be

changed by the program. That is, you can tell the compiler that the specified variables have a _const_ant

value throughout the program’s execution. If you try to assign a value to a

 variable after

initializing it, or try to increment or decrement it, the compiler might issue an error message, although

it is not required to do so. One of the motivations for the

 attribute in the language is that it

allows the compiler to place your

 variables into read-only memory. (Normally, the

instructions of your program are also placed into read-only memory.)

As an example of the

 attribute, the line

**Click here to view code image**

declares the

 variable

. This tells the compiler that this variable will not be modified by

the program. If you subsequently wrote a line like this in your program:

the

 compiler would give you an error message similar to this:

**Click here to view code image**

Returning to Program 6.7, the character array

 is set up to contain the 16 possible

digits that will be displayed for the converted number. It is declared as a

 array because its

contents will not be changed after it is initialized. Note that this fact also aids in the program’s

readability.

The array

 is defined to contain a maximum of 64 digits, which holds the

results of converting the largest possible

 integer to the smallest possible base (base 2) on just

about all machines. The variable

 is defined to be of type

 so that

relatively large numbers can be converted if desired. Finally, the variables

 (to contain the

desired conversion base) and

 (to index into the

 array) are both

defined to be of type

.

After the user keys in the values of the number to be converted and the base—note that the

call to read in a

 integer value takes the format characters

—the program then enters a

loop to perform the conversion. The

 was chosen so that at least one digit appears in the

 array even if the user keys in the number zero to be converted.

Inside the loop, the

 modulo the

 is computed to determine the next digit.

This digit is stored inside the

 array, and the

 in the array is

incremented by 1. After dividing the

 by the base, the conditions of the

 loop

are checked. If the value of

 is , the loop terminates; otherwise, the loop is

repeated to determine the next digit of the converted number.

When the

 loop is complete, the value of the variable

 is the number of digits in the

converted number. Because this variable is incremented one time too many inside the

 loop, its

value is initially decremented by 1 in the

 loop. The purpose of this

 loop is to display the

converted number at the terminal. The

 loop sequences through the

 array

in _reverse_ sequence to display the digits in the correct order.

Each digit from the

 array is in turn assigned to the variable

. For

the numbers 10 through 15 to be correctly displayed using the letters A through F, a lookup is then

made inside the array

, using the value of

 as the index. For the digits 0

through 9, the corresponding location in the array

 contains nothing more than the

characters

 through

 (which as you recall _are_ distinct from the integers 0 through 9).

Locations 10 through 15 of the array contain the characters

 through

. So, if the value of

 is 10, for example, the character contained in

, or

, is

displayed. And if the value of

 is , the character

 as contained in

 is displayed.

When the value of

 becomes less than zero, the

 loop is finished. At this point, the

program displays a newline character, and program execution is terminated.

Incidentally, you might be interested in knowing that you could have easily avoided the intermediate

step of assigning the value of

 to

 by directly

specifying this expression as the subscript of the

 array in the

 call. In

other words, the expression

**Click here to view code image**

could have been supplied to the

 routine with the same results achieved. Of course, this

expression is a bit more cryptic than the two equivalent expressions used by the program.

It should be pointed out that the preceding program is a bit sloppy. No check was ever made to ensure

that the value of

 was between 2 and 16. If the user had entered  for the value of the base, the

division inside the

 loop would have been a division by zero. You should never allow this to

happen. In addition, if the user had keyed in  as the value of the base, the program would enter an

infinite loop because the value of

 would never reach zero. If the user had

entered a base value that was greater than 16, you might have exceeded the bounds of the

 array later in the program. That’s another “gotcha” that you must avoid because the C

system does not check this condition for us.

In Chapter 7, “Working with Functions,” you rewrite this program and resolve these issues. But now,

it’s time to look at an interesting extension to the notion of an array.

**Multidimensional Arrays**

The types of arrays that you have been exposed to so far are all linear arrays—that is, they all dealt

with a single dimension. The C language allows arrays of any dimension to be defined. In this section,

you take a look at two-dimensional arrays.

One of the most natural applications for a two-dimensional array arises in the case of a matrix.

Consider the 4 × 5 matrix shown in Table 6.2.

**Table 6.2**** A 4 × 5 Matrix**

In mathematics, it is quite common to refer to an element of a matrix by use of a

 subscript.

So if you call the preceding matrix _M_, the notation _M_i,j refers to the element in the _i_th row, _j_th column,

where _i_ ranges from 1 to 4, and _j_ ranges from 1 to 5. The notation _M_3,2 refers to the value

, which

is found in the 3rd row, 2nd column of the matrix. In a similar fashion, _M_4,5 refers to the element

contained in the 4th row, 5th column: the value .

In C, you can use an analogous notation when referring to elements of a two-dimensional array.

However, because C likes to start numbering things at zero, the 1st row of the matrix is actually row

0, and the 1st column of the matrix is column 0. The preceding matrix would then have row and

column designations, as shown in Table 6.3.

**Table 6.3**** A 4 × 5 Matrix in C**

Whereas in mathematics the notation _M__i,j_ is used, in C the equivalent notation is

Remember, the first index number refers to the row number, whereas the second index number

references the column. So the statement

adds the value contained in row 0, column 2—which is `−`—to the value contained in row 2, column

4—which is

—and assigns the result of

 to the variable

.

Two-dimensional arrays are declared the same way that one-dimensional arrays are; thus

declares the array  to be a two-dimensional array consisting of 4 rows and 5 columns, for a total of

20 elements. Each position in the array is defined to contain an integer value.

Two-dimensional arrays can be initialized in a manner analogous to their one-dimensional

counterparts. When listing elements for initialization, the

 are listed by row. Brace pairs are

used to separate the list of initializers for one row from the next. So to define and initialize the array

 to the elements listed in Table 6.3, a statement such as the following can be used:

**Click here to view code image**

Pay particular attention to the syntax of the preceding statement. Note that commas are required after

each brace that closes off a row, except in the case of the final row. The use of the inner pairs of

braces is actually optional. If not supplied, initialization proceeds by row. Thus, the preceding

statement could also have been written as follows:

**Click here to view code image**

As with one-dimensional arrays, it is not required that the entire array be initialized. A statement such

as

**Click here to view code image**

only initializes the first three elements of each row of the matrix to the indicated values. The

remaining values are set to . Note that, in this case, the inner pairs of braces _are required_ to force

the correct initialization. Without them, the first two rows and the first two elements of the third row

would have been initialized instead. (Verify to yourself that this is the case.)

Subscripts can also be used in the initialization list, in a like manner to single-dimensional arrays. So

the declaration

**Click here to view code image**

initializes the three indicated elements of

 to the specified values. The unspecified elements

are set to zero by default.

**Variable Length Arrays****1**

1. _The ANSI C11 standard makes support for variable length arrays optional. Check your compiler documentation to see if_

_in fact this feature is supported._

This section discusses a feature in the language that enables you to work with arrays in your programs

without having to give them a constant size.

In the examples in this chapter, you have seen how the size of an array is declared to be of a specific

size. The C language allows you to declare arrays of a variable size. For example, Program 6.3 only

calculates the first 15 Fibonacci numbers. But what if you want to calculate 100 or even 500

Fibonacci numbers? Or, what if you want to have the user specify the number of Fibonacci numbers to

generate? Study Program 6.8 to see one method for resolving this problem.

```
Program 6.8 Generating Fibonacci Numbers Using Variable Length Arrays
```

**Click here to view code image**

```
Program 6.8 Output
```

**Click here to view code image**

```
50
```

Program 6.8 has several points worth discussing. First, the variables  and

 are declared.

The latter variable is used to store the requested number of Fibonacci numbers that the user wants to

generate. Notice the range of the entered value is checked by the program, which is good

programming practice. If the value is out of range (that is, less than  or greater than

), the program

displays a message and returns a value of . Executing the

 statement at that point in the

program causes the program to terminate immediately, and no further statements are executed. As

noted in Chapter 2, “Compiling and Running Your First Program,” the nonzero value that is returned

indicates by convention that the program terminated with an error condition, and that fact could be

tested by another program if desired.

After the number has been entered by the user, you see the statement

**Click here to view code image**

The

 array is declared to contain

 elements. This is called a variable length

array because the size of the array is specified by a variable and not by a constant expression. Also,

as previously noted, a variable can be declared anywhere in a program, as long as the declaration

occurs before the variable is first used. So although this declaration appears out of place, it’s

perfectly legitimate. It’s not usually considered good programming style to do this, however, mainly

because, by convention, the variable declarations are often grouped together so someone reading the

program can see the variables and their types in one place.

Because Fibonacci numbers get large very quickly, the array is declared to contain the largest

positive integer value you can specify, namely an

. As an exercise,

you might want to determine the largest Fibonacci number that you can store inside an

 variable on your computer.

The rest of the program is self-explanatory: The requested number of Fibonacci numbers are

calculated and then displayed to the user. The execution of the program is then complete.

A technique known as _dynamic memory allocation_ is also often used to allocate space for arrays

while a program is executing. This involves using functions such as

 and

 that

are in the standard C library. This topic is discussed in detail in Chapter 16, “Miscellaneous and

Advanced Features.”

You have seen how arrays are powerful constructs that are available in virtually all programming

languages. A program example showing the use of multidimensional arrays is deferred to Chapter 7,

which begins a detailed discussion of one of the most important concepts in the C language—the

program _function_. Before proceeding to that chapter, however, try to work the following exercises.

**Exercises**

**1.** Type in and run the eight programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** Modify Program 6.1 so that the elements of the array

 are initially set to . Use a

loop to perform the initialization.

**3.**Program 6.2 permits only 20 responses to be entered. Modify that program so that any number

of responses can be entered. So that the user does not have to count the number of responses in

the list, set up the program so that the value

 can be keyed in by the user to indicate that the

last response has been entered. (_Hint:_ You can use the

 statement here if you want to exit

your loop.)

**4.** Write a program that calculates the average of an array of 10 floating-point values.

**5.** What output do you expect from the following program?

**Click here to view code image**

**6.** You don’t need to use an array to generate Fibonacci numbers. You can simply use three

variables: two to store the previous two Fibonacci numbers and one to store the current one.

Rewrite Program 6.3 so that arrays are not used. Because you’re no longer using an array, you

need to display each Fibonacci number as you generate it.

**7.** Prime numbers can also be generated by an algorithm known as the _Sieve of Eratosthenes_. The

algorithm for this procedure is presented here. Write a program that implements this algorithm.

Have the program find all prime numbers up to n = 150. What can you say about this algorithm

as compared to the ones used in the text for calculating prime numbers?

**Sieve of Eratosthenes Algorithm**

**To Display All Prime Numbers Between 1 and n**

**Step 1:** Define an array of integers _P_. Set all elements _P__i_ to 0, 2 <= _i_ <= n.

**Step 2:** Set _i_ to 2.

**Step 3:** If _i_ > _n_, the algorithm terminates.

**Step 4:** If _P__i_ is 0, then _i_ is prime.

**Step 5:** For all positive integer values of _j_, such that _i_ x _j_ ≤ _n_, set _P__i_x_j_ to 1.

**Step 6:** Add 1 to _i_ and go to step 3.

**8.** Find out if your compiler supports variable-length arrays. If it does, write a small program to

test the feature out.

## 7. Working with Functions

Behind all well-written programs in the C programming language lies the same fundamental element

—the function. You’ve used functions in every program that you’ve encountered so far. The

 and

 routines are examples of functions. Indeed, each and every program also

uses a function called

. You may be wondering, “What’s the big deal about functions?” When

you start breaking down the your programming task into functions, your code will be easier to write,

read, understand, debug, modify, and maintain. Obviously, anything that can accomplish all of these

things is worthy of a bit of fanfare. As a result this is a chapter packed with important information,

including

 Understanding the basics of functions.

 Explaining local, global, automatic, and static variables.

 Using single-dimensional and multi-dimensional arrays with functions.

 Returning data from functions

 Using functions to execute top-down programming

 Calling functions from within other functions, as well as recursive functions.

**Defining a Function**

First, you must understand what a function is, and then you can proceed to find out how it can be most

effectively used in the development of programs. Go back to the very first program that you wrote

(Program 2.1), which displayed the phrase “Programming is fun.”:

**Click here to view code image**

Here is a function called

 that does the same thing:

**Click here to view code image**

The differences between

 and the function

 from Program 2.1 is in the

first and last line. The first line of a function definition tells the compiler (in order from left to right)

four things about the function:

**1.** Who can call it (discussed in Chapter 14, “Working with Larger Programs”)

**2.** The type of value it returns

**3.** Its name

**4.** The arguments it takes

The first line of the

 function definition tells the compiler that the function

returns no value (the first use of the keyword

), its name is

, and that it takes

no arguments (the second use of the keyword

). You learn more details about the

keyword shortly.

Obviously, choosing meaningful function names is just as important as choosing meaningful variable

names—the choice of names greatly affects the program’s readability.

Recall from discussions of Program 2.1 that

 is a specially recognized name in the C system

that always indicates where the program is to begin execution. You must _always_ have a

. You

can add a

 function to the preceding code to end up with a complete program, as shown in

Program 7.1.

```
Program 7.1 Writing a Function in C
```

**Click here to view code image**

```
Program 7.1 Output
```

Program 7.1 consists of _two_ functions:

 and

. Program execution always

begins with

. Inside that function, the statement

appears. This statement indicates that the function

 is to be executed. The open

and close parentheses are used to tell the compiler that

 is a function and that no

arguments or values are to be passed to this function (which is consistent with the way the function is

defined in the program). When a function call is executed, program execution is transferred directly to

the indicated function. Inside the

 function, the

 statement is executed

to display the message “Programming is fun.”. After the message has been displayed, the

 routine is finished (as signaled by the closing brace) and the program _returns_ to

the

 routine, where program execution continues at the point where the function call was

executed. By this time you may have noted that the terms _function_ and _routine_ are used

interchangeably—the two terms basically mean the same thing.

Note that it is acceptable to insert a

 statement at the end of

 like this:

Because

 does not return a value, no value is specified for the

. This

statement is optional because reaching the end of a function without executing a

 has the

effect of exiting the function anyway without returning a value. In other words, either with or without

the

 statement, the behavior on exit from

 is identical.

As mentioned previously, the idea of calling a function is not new. The

 and

routines are both program functions. The main distinction here is that these routines did not have to be

written by you because they are a part of the standard C library. When you use the

function to display a message or program results, execution is transferred to the

 function,

which performs the required tasks and then returns back to the program. In each case, execution is

returned to the program statement that immediately follows the call to the function.

Now try to predict the output from Program 7.2.

```
Program 7.2 Calling Functions
```

**Click here to view code image**

```
Program 7.2 Output
```

Execution of the preceding program starts at

, which contains two calls to the

 function. When the first call to the function is executed, control is sent directly

to the

 function, which displays the message “Programming is fun.” and then

returns to the

 routine. Upon return, another call to the

 routine is

encountered, which results in the execution of the same function a second time. After the return is

made from the

 function, execution is terminated.

As a final example of the

 function, try to predict the output from Program 7.3

```
Program 7.3 More on Calling Functions
```

**Click here to view code image**

```
Program 7.3 Output
```

**Arguments and Local Variables**

When the

 function is called, you always supply one or more values to the function, the

first value being the format string and the remaining values being the specific program results to be

displayed. These values, called _arguments_, greatly increase the usefulness and flexibility of a

function. Unlike your

 routine, which displays the same message each time it is

called, the

 function displays whatever you tell it to display.

You can define a function that accepts arguments. In Chapter 4, “Program Looping,” you developed an

assortment of programs for calculating triangular numbers. Here, you define a function to generate a

triangular number, called appropriately enough,

. As an

argument to the function, you specify which triangular number to calculate. The function then

calculates the desired number and displays the results at the terminal. Program 7.4 shows the function

to accomplish this task and a

 routine to try it out.

```
Program 7.4 Calculating the th Triangular Number
```

**Click here to view code image**

```
Program 7.4 Output
```

**Function Prototype Declaration**

The function

 requires a bit of explanation. The first line of

the function:

**Click here to view code image**

is called the _function prototype declaration_. It tells the compiler that

 is a function that returns no value (the keyword

) and

that takes a single argument, called , which is an

. The name that is chosen for an argument,

called its _formal parameter name_, as well as the name of the function itself, can be any valid name

formed by observing the naming rules outlined in Chapter 3, “Variables, Data Types, and Arithmetic

Expressions,” for forming variable names. For obvious reasons, you should choose meaningful

names.

After the formal parameter name has been defined, it can be used to refer to the argument anywhere

inside the body of the function.

The beginning of the function’s definition is indicated by the opening curly brace. Because you want

to calculate the th triangular number, you have to set up a variable to store the value of the triangular

number as it is being calculated. You also need a variable to act as your loop index. The variables

 and  are defined for these purposes and are declared to be of type

.

These variables are defined and initialized in the same manner that you defined and initialized your

variables inside the

 routine in previous programs.

**Automatic Local Variables**

Variables defined inside a function are known as _automatic local_ variables because they are

automatically “created” each time the function is called, and because their values are local to the

function. The value of a local variable can only be accessed by the function in which the variable is

defined. Its value cannot be accessed by any other function. If an initial value is given to a variable

inside a function, that initial value is assigned to the variable _each_ time the function is called.

When defining a local variable inside a function, it is more precise in C to use the keyword

before the definition of the variable. An example of this is as follows:

**Click here to view code image**

Because the C compiler assumes by default that any variable defined inside a function is an automatic

local variable, the keyword

 is seldom used, and for this reason it is not used in this book.

Returning to the program example, after the local variables have been defined, the function calculates

the triangular number and displays the results. The closing brace then defines the end of the function.

Inside the

 routine, the value

 is passed as the argument in the first call to

. Execution is then transferred directly to the function where

the value

_becomes the value of the formal parameter_  inside the function. The function then

proceeds to calculate the value of the 10th triangular number and display the result.

The next time that

 is called, the argument 20 is passed. In a

similar process, as described earlier, this value becomes the value of  inside the function. The

function then proceeds to calculate the value of the 20th triangular number and display the answer at

the terminal.

For an example of a function that takes more than one argument, rewrite the greatest common divisor

program (Program 4.7) in function form. The two arguments to the function are the two numbers

whose greatest common divisor (_gcd_) you want to calculate. See Program 7.5.

```
Program 7.5 Revising the Program to Find the Greatest Common Divisor
```

**Click here to view code image**

```
Program 7.5 Output
```

**Click here to view code image**

The function

 is defined to take two integer arguments. The function refers to these arguments

through their formal parameter names  and . After declaring the variable

 to be of type

,

the program displays the values of the arguments  and , together with an appropriate message. The

function then calculates and displays the greatest common divisor of the two integers.

You might be wondering why there are two

 statements inside the function

. You must

display the values of  and  _before_ you enter the

 loop because their values are changed

inside the loop. If you wait until after the loop has finished, the values displayed for  and  do not at

all resemble the original values that were passed to the routine. Another solution to this problem is to

assign the values of  and  to two variables before entering the

 loop. The values of these

two variables can then be displayed together with the value of  (the greatest common divisor) using

a single

 statement after the

 loop has completed.

**Returning Function Results**

The functions in Programs 7.4 and 7.5 perform some straightforward calculations and then display the

results of the calculations at the terminal. However, you might not always want to have the results of

your calculations displayed. The C language provides you with a convenient mechanism whereby the

results of a function can be _returned_ to the calling routine. This is not new to you because you’ve

used it in all previous programs to return from

. The general syntax of this construct is

straightforward enough:

```
expression
```

This statement indicates that the function is to return the value of `expression` to the calling routine.

Parentheses are placed around `expression` by some programmers as a matter of programming

style, but their use is optional.

An appropriate

 statement is not enough. When the function declaration is made, you must

also declare the _type of value the function returns_. This declaration is placed immediately _before_ the

function’s name. Each of the previous examples in this book defined the function

 to return an

integer value, which is why the keyword

 is placed directly before the function name. On the

other hand, a function declaration that starts like this:

**Click here to view code image**

begins the definition of a function

, which takes one

 argument called

 and which _returns_ a floating-point value. Similarly,

defines a function

 with integer arguments  and  that returns an integer value. In fact, you can

modify Program 7.5 so that the greatest common divisor is not displayed by the function

 but is

instead returned to the

 routine, as shown in Program 7.6.

```
Program 7.6 Finding the Greatest Common Divisor and Returning the Results
```

**Click here to view code image**

```
Program 7.6 Output
```

**Click here to view code image**

After the value of the greatest common divisor has been calculated by the

 function, the

statement

is executed. This has the effect of returning the value of , which is the value of the greatest common

divisor, back to the calling routine.

You might be wondering what you can do with the value that is returned to the calling routine. As you

can see from the

 routine, in the first two cases, the value that is returned is stored in the

variable

. More precisely, the statement

says to call the function

 with the arguments 150 and 35 and to store the value that is returned

by this function in the variable

.

The result that is returned by a function does not have to be assigned to a variable, as you can see by

the last statement in the

 routine. In this case, the result returned by the call

is passed directly to the

 function, where its value is displayed.

A C function can only return a single value in the manner just described. Unlike some other languages,

C makes no distinction between subroutines (procedures) and functions. In C, there is only the

function, which can optionally return a value. If the declaration of the type returned by a function is

omitted, the C compiler assumes that the function returns an

—if it returns a value at all. Some C

programmers take advantage of the fact that functions are assumed to return an

 by default and

omit the return type declaration. This is poor programming practice and should be avoided. When a

function returns a value, make certain you declare the type of value returned in the function’s header,

if only for the sake of improving the program’s readability. In this manner, you can always identify

from the function header not only the function’s name and the number and type of its arguments, but

also if it returns a value and the returned value’s type.

As noted earlier, a function declaration that is preceded by the keyword

 explicitly informs the

compiler that the function does not return a value. A subsequent attempt at using the function in an

expression, as if a value were returned, results in a compiler error message. For example, because

the

 function of Program 7.4 did not return a value, you

placed the keyword

 before its name when defining the function. Subsequently attempting to use

this function as if it returned a value, as in

**Click here to view code image**

results in a compiler error.

In a sense, the

 data type is actually defining the _absence_ of a data type. Therefore, a function

declared to be of type

 has no value and cannot be used as if it does have a value in an

expression.

In Chapter 5, “Making Decisions,” you wrote a program to calculate and display the absolute value of

a number. Now, write a function that takes the absolute value of its argument and then returns the

result. Instead of using integer values as you did in Program 5.1, write this function to take a floating

value as an argument and to return the answer as type

, as shown in Program 7.7.

```
Program 7.7 Calculating the Absolute Value
```

**Click here to view code image**

```
Program 7.7 Output
```

The

 function is relatively straightforward. The formal parameter called  is

tested against zero. If it is less than zero, the value is negated to take its absolute value. The result is

then returned back to the calling routine with an appropriate

 statement.

You should note some interesting points with respect to the

 routine that tests out the

 function. In the first call to the function, the value of the variable

, initially

set to `−`

, is passed. Inside the function itself, this value is assigned to the variable . Because

the result of the

 test is TRUE, the statement that negates the value of  is executed, thereby setting

the value of  to

. In the next statement, the value of  is returned to the

 routine where

it is assigned to the variable

 and is then displayed.

When the value of  is changed inside the

 function, this in no way affects the

value of the variable

. When

 was passed to the

 function, its _value was_

_automatically copied_ into the formal parameter  by the system. Therefore, any changes made to the

value of  inside the function affect only the value of  and not the value of

. This is verified by

the second

 call, which displays the unchanged value of

. Make certain you understand

that it’s not possible for a function to directly change the value of any of its arguments—it can only

change copies of them.

The next two calls to the

 function illustrate how the result returned by a

function can be used in an arithmetic expression. The absolute value of

 is added to the absolute

value of

 and the sum is assigned to the variable

.

The fourth call to the

 function introduces the notion that the type of argument

that is passed to a function should agree with the type of argument as declared inside the function.

Because the function

 expects a floating value as its argument, the integer

variable

 is first cast to type

 before the call is made. If you omit the cast operation, the

compiler does it for you anyway because it knows the

 function is expecting a

floating argument. (This is verified by the fifth call to the

 function.) However,

it’s clearer what’s going on if you do the casting yourself rather than relying on the system to do the

conversion for you.

The final call to the

 function shows that the rules for evaluation of arithmetic

expressions also pertain to values returned by functions. Because the value returned by the

 function is declared to be of type

, the compiler treats the division

operation as the division of a floating-point number by an integer. As you recall, if one operand of a

term is of type

, the operation is performed using floating arithmetic. In accordance with this

rule, the division of the absolute value of −6.0 by 4 produces a result of 1.5.

Now that you’ve defined a function that computes the absolute value of a number, you can use it in any

future programs in which you might need such a calculation performed. In fact, the next program

(Program 7.8) is just such an example.

**Functions Calling Functions Calling...**

With most cell phones having calculator apps on them, it’s usually no big deal to find the square root

of a particular number should the need arise. But years ago, students were taught manual techniques

that could be used to arrive at an approximation of the square root of a number. One such

approximation method that lends itself most readily to solution by a computer is known as the

_Newton-Raphson Iteration Technique_. In Program 7.8, you write a square root function that uses this

technique to arrive at an approximation of the square root of a number.

The Newton-Raphson method can be easily described as follows. You begin by selecting a “guess” at

the square root of the number. The closer that this guess is to the actual square root, the fewer the

number of calculations that have to be performed to arrive at the square root. For the sake of

argument, however, assume that you are not very good at guessing and, therefore, always make an

initial guess of 1.

The number whose square root you want to obtain is divided by the initial guess and is then added to

the value of

. This intermediate result is then divided by 2. The result of this division becomes

the new guess for another go-around with the formula. That is, the number whose square root you are

calculating is divided by this new guess, added into this new guess, and then divided by 2. This result

then becomes the new guess and another iteration is performed.

Because you don’t want to continue this iterative process forever, you need some way of knowing

when to stop. Because the successive guesses that are derived by repeated evaluation of the formula

get closer and closer to the true value of the square root, you can set a limit that you can use for

deciding when to terminate the process. The difference between the square of the guess and the

number itself can then be compared against this limit—usually called

 (

. If the

difference is less than , the desired accuracy for the square root has been obtained and the iterative

process can be terminated.

This procedure can be expressed in terms of an algorithm, as shown next.

**Newton-Raphson Method to Compute the Square Root of ****_x_**

**Step 1.** Set the value of

 to .

**Step 2.** If

2`x`|

, proceed to step 4.

**Step 3.** Set the value of

 to (`x`

 and return to step 2.

**Step 4.** The

 is the approximation of the square root.

It is necessary to test the _absolute_ difference of

 and  against  in step 2 because the value

of

 can approach the square root of  from either side.

Now that you have an algorithm for finding the square root at your disposal, it once again becomes a

relatively straightforward task to develop a function to calculate the square root. For the value of  in

the following function, the value

 was arbitrarily chosen. See the example in Program 7.8.

```
Program 7.8 Calculating the Square Root of a Number
```

**Click here to view code image**

```
Program 7.8 Output
```

**Click here to view code image**

The actual values that are displayed by running this program on your computer system might differ

slightly in the less significant digits.

The preceding program requires a detailed analysis. The

 function is defined

first. This is the same function that was used in Program 7.7.

Next, you find the

 function. This function takes one argument named  and returns a

value of type

. Inside the body of the function, two local variables named

 and

 are defined. The value of

, which is used to determine when to end the iteration

process, is set to

. You can change

 to an even smaller value.

The smaller the value of

, the more accurate the result will be, but a smaller value will

also take more time to calculate the result. The value of your

 at the square root of the number

is initially set to

. These initial values are assigned to these two variables each time that the

function is called.

After the local variables have been declared, a

 loop is set up to perform the iterative

calculations. The statement that immediately follows the

 condition is repetitively executed as

long as the absolute difference between

 and  is greater than or equal to

. The

expression

is evaluated and the result of the evaluation is passed to the

 function. The result

returned by the

 function is then compared against the value of

. If the

value is greater than or equal to

, the desired accuracy of the square root has not yet been

obtained. In that case, another iteration of the loop is performed to calculate the next value of

.

Eventually, the value of

 is close enough to the true value of the square root, and the

loop terminates. At that point, the value of

 is returned to the calling program. Inside the

 function, this returned value is passed to the

 function, where it is displayed.

You might have noticed that _both_ the

 function and the

function have formal parameters named . The C compiler doesn’t get confused, however, and keeps

these two values distinct.

In fact, a function always has its own set of formal parameters. So the formal parameter  used inside

the

 function is distinct from the formal parameter  used inside the

 function.

The same is true for local variables. You can declare local variables with the same name inside as

many functions as you want. The C compiler does not confuse the usage of these variables because a

local variable can only be accessed within the function it is defined. Another way of saying this is

that the _scope_ of a local variable is the function in which it is defined. (As you discover in Chapter

10, “Pointers,” C does provide a mechanism for indirectly accessing a local variable from outside of

a function.)

Based upon this discussion, you can understand that when the value of

 is passed to the

 function and assigned to the formal parameter , this assignment has

absolutely _no_ effect on the value of  inside the

 function.

**Declaring Return Types and Argument Types**

As mentioned previously, the C compiler assumes that a function returns a value of type

 as the

default case. More specifically, when a call is made to a function, the compiler assumes that the

function returns a value of type

 unless either of the following has occurred:

**1.** The function has been defined in the program before the function call is encountered.

**2.** The value returned by the function has been _declared_ before the function call is encountered.

In Program 7.8, the

 function is defined before the compiler encounters a call

to this function from within the

 function. The compiler knows, therefore, that when

this call is encountered, the

 function will return a value of type

. Had

the

 function been defined _after_ the

 function, then upon

encountering the call to the

 function, the compiler would have assumed that

this function returned an integer value. Most C compilers catch this error and generate an appropriate

diagnostic message.

To be able to define the

 function _after_ the

 function (or even

in another file—see Chapter 14), you must _declare_ the type of result returned by the

 function _before_ the function is called. The declaration can be made inside the

 function itself, or outside of any function. In the latter case, the declaration is

usually made at the beginning of the program.

Not only is the function declaration used to declare the function’s return type, but it is also used to tell

the compiler how many arguments the function takes and what their types are.

To declare

 as a function that returns a value of type

 and that takes a

single argument, also of type

, the following declaration is used:

As you can see, you just have to specify the argument type inside the parentheses, and not its name.

You can optionally specify a “dummy” name after the type if you want:

**Click here to view code image**

This name doesn’t have to be the same as the one used in the function definition—the compiler

ignores it anyway.

A foolproof way to write a function declaration is to simply use your text editor to make a copy of the

first line from the actual definition of the function. Remember to place a semicolon at the end.

If the function doesn’t take an argument, use the keyword

 between the parentheses. If the

function doesn’t return a value, this fact can also be declared to thwart any attempts at using the

function as if it does:

**Click here to view code image**

If the function takes a variable number of arguments (such as is the case with

 and

), the compiler must be informed. The declaration

**Click here to view code image**

tells the compiler that

 takes a character _pointer_ as its first argument (more on that later),

and is followed by any number of additional arguments (the use of the ...). The functions

and

 are declared in the special file

. This is why you have been placing the

following line at the start of each of your programs:

Without this line, the compiler can assume

 and

 take a fixed number of

arguments, which could result in incorrect code being generated.

The compiler automatically converts your arguments to the appropriate types when a function is

called, but only if you have placed the function’s definition or have declared the function and its

argument types before the call.

Here are some reminders and suggestions about functions:

**1.** Remember that, by default, the compiler assumes that a function returns an

.

**2.** When defining a function that returns an

, define it as such.

**3.** When defining a function that doesn’t return a value, define it as

.

**4.** The compiler converts your arguments to agree with the ones the function expects only if you

have previously defined or declared the function.

**5.** To play it safe, declare all functions in your program, even if they are defined before they are

called. (You might decide later to move them somewhere else in your file or even to another

file.)

**Checking Function Arguments**

The square root of a negative number takes you away from the realm of real numbers and into the area

of imaginary numbers. So what happens if you pass a negative number to your

function? The fact is, the Newton-Raphson process would never converge; that is, the value of

 would not get closer to the correct value of the square root with each iteration of the loop.

Therefore, the criteria set up for termination of the

 loop would _never_ be satisfied, and the

program would enter an infinite loop. Execution of the program would have to be abnormally

terminated by typing in some command or pressing a special key combination (such as Ctrl+C_)_.

Obviously, you should modify the program to correctly account for this situation. You could put the

burden on the calling routine and mandate that it never pass a negative argument to the

 function. Although this approach might seem reasonable, it does have its

drawbacks. Eventually, you would develop a program that used the

 function but

which forgot to check the argument before calling the function. If a negative number were then passed

to the function, the program would go into an infinite loop as described and would have to be aborted.

A much wiser and safer solution to the problem is to place the onus of checking the value of the

argument on the

 function itself. In that way, the function is “protected” from _any_

program that uses it. A reasonable approach to take is to check the value of the argument  inside the

function and then (optionally) display a message if the argument is negative. The function can then

immediately return without performing its calculations. As an indication to the calling routine that the

 function did not work as expected, a value not normally returned by the function

could be returned.1

1. _The square root routine in the standard C library is called_`sqrt()`_and it returns a domain error if a negative argument is_

_supplied. The actual value that is returned is implementation-defined. On some systems, if you try to display such a value, it_

_displays as_`nan`_, which means not a number._

The following is a modified

 function, which tests the value of its argument and

which also includes a prototype declaration for the

 function as described in

the previous section.

**Click here to view code image**

If a negative argument is passed to the preceding function, an appropriate message is displayed, and

the value `−`

 is immediately returned to the calling routine. If the argument is not negative,

calculation of the square root proceeds as previously described.

As you can see from the modified

 function (and as you also saw in the last example

from Chapter 6, “Working with Arrays”), you can have more than one

 statement in a

function. Whenever a

 is executed, control is immediately sent back to the calling function;

any program statements in the function that appear after the

 are not executed. This fact also

makes the

 statement ideal for use by a function that does not return a value. In such a case,

as noted earlier in this chapter, the

 statement takes the simpler form

because no value is to be returned. Obviously, if the function _is_ supposed to return a value, this form

cannot be used to return from the function.

**Top-Down Programming**

The notion of functions that call functions that in turn call functions, and so on, forms the basis for

producing good, structured programs. In the

 routine of Program 7.8, the

function is called several times. All the details concerned with the actual calculation of the square

root are contained within the

 function itself, and not within

. Thus, you

can write a call to this function before you even write the instructions of the function itself, as long as

you specify the arguments that the function takes and the value that it returns.

Later, when proceeding to write the code for the

 function, this same type of _top-_

_down programming_ technique can be applied: You can write a call to the

function without concerning yourself at that time with the details of operation of that function. All you

need to know is that you _can_ develop a function to take the absolute value of a number.

The same programming technique that makes programs easier to write also makes them easier to read.

Thus, the reader of Program 7.8 can easily determine upon examination of the

 routine that

the program is simply calculating and displaying the square root of three numbers. She need not sift

through all of the details of how the square root is actually calculated to glean this information. If she

wants to get more involved in the details, she can study the specific code associated with the

 function. Inside that function, the same discussion applies to the

 function. She does not need to know how the absolute value of a number is

calculated to understand the operation of the

 function. Such details are relegated to

the

 function itself, which can be studied if a more detailed knowledge of its

operation is desired.

**Functions and Arrays**

As with ordinary variables and values, it is also possible to pass the value of an array element and

even an entire array as an argument to a function. To pass a single array element to a function (which

is what you did in Chapter 6 when you used the

 function to display the elements of an

array), the array element is specified as an argument to the function in the normal fashion. So, to take

the square root of

 and assign the result to a variable called

, a

statement such as

**Click here to view code image**

does the trick.

Inside the

 function itself, nothing special has to be done to handle single array

elements passed as arguments. In the same manner as with a simple variable, the value of the array

element is copied into the value of the corresponding formal parameter when the function is called.

Passing an entire array to a function is an entirely new ball game. To pass an array to a function, it is

only necessary to list the name of the array, _without any subscripts_, inside the call to the function. As

an example, if you assume that

 has been declared as an array containing 100

elements, the expression

in effect passes the entire 100 elements contained in the array

 to the function called

. Naturally, on the other side of the coin, the

 function must be expecting an

entire array to be passed as an argument and must make the appropriate formal parameter declaration.

So the

 function might look something like this:

**Click here to view code image**

The declaration defines the function

 as returning a value of type

 and as taking as

its argument an array containing 100 integer elements. References made to the formal parameter array

 reference the appropriate elements inside the array that was passed to the function. Based

upon the function call previously shown and the corresponding function declaration, a reference made

to

, for example, would actually reference the value of

.

For your first program that illustrates a function that takes an array as an argument, you can write a

function

 to find the minimum value in an array of 10 integers. This function, together with a

 routine to set up the initial values in the array, is shown in Program 7.9.

```
Program 7.9 Finding the Minimum Value in an Array
```

**Click here to view code image**

```
Program 7.9 Output
69
97
```

```
65
87
69
86
78
67
92
90
```

The first thing that catches your eye inside

 is the prototype declaration for the

function. This tells the compiler that

 returns an

 and takes an array of 10 integers.

Remember, it’s not necessary to make this declaration here because the

 function is

defined before it’s called from inside

. However, play it safe throughout the rest of this text

and declare all functions that are used.

After the array

 is defined, the user is prompted to enter 10 values. The

 call

places each number as it is keyed in into

, where  ranges from  through . After all

the values have been entered, the

 function is called with the array

 as an

argument.

The formal parameter name

 is used to reference the elements of the array inside the

function. It is declared to be an array of 10 integer values. The local variable

 is used to

store the minimum value in the array and is initially set to

, the first value in the array.

The

 loop sequences through the remaining elements of the array, comparing each element in turn

against the value of

. If the value of

 is less than

, a new

minimum in the array has been found. In such a case, the value of

 is reassigned to this

new minimum value and the scan through the array continues.

When the

 loop has completed execution,

 is returned to the calling routine, where it

is assigned to the variable

 and is then displayed.

With your general-purpose

 function in hand, you can use it to find the minimum of _any_

array containing 10 integers. If you had five different arrays containing 10 integers each, you could

simply call the

 function five separate times to find the minimum value of each array. In

addition, you can just as easily define other functions to perform tasks, such as finding the maximum

value, the median value, the mean (average) value, and so on.

By defining small, independent functions that perform well-defined tasks, you can build upon these

functions to accomplish more sophisticated tasks and also make use of them for other related

programming applications. For example, you could define a function

, which takes

an array as an argument and perhaps, in turn, calls a

 function, a

 function, and so on, to accumulate statistics about an array. This type of

program methodology is the key to the development of programs that are easy to write, understand,

modify, and maintain.

Of course, your general-purpose

 function is not so general purpose in the sense that it

only works on an array of precisely 10 elements. But this problem is relatively easy to rectify. You

can extend the versatility of this function by having it take the number of elements in the array as an

argument. In the function declaration, you can then omit the specification of the number of elements

contained in the formal parameter array. The C compiler actually ignores this part of the declaration

anyway; all the compiler is concerned with is the fact that an array is expected as an argument to the

function and not how many elements are in it.

Program 7.10 is a revised version of Program 7.9 in which the

 function finds the

minimum value in an integer array of arbitrary length.

```
Program 7.10 Revising the Function to Find the Minimum Value in an Array
```

**Click here to view code image**

```
Program 7.10 Output
```

This time, the function

 is defined to take two arguments: first, the array whose minimum

you want to find and second, the number of elements in the array. The open and close brackets that

immediately follow

 in the function header serve to inform the C compiler that

 is

an array of integers. As stated previously, the compiler really doesn’t need to know how large it is.

The formal parameter

 replaces the constant

 as the upper limit inside the

 statement. So the

 statement sequences through the array from

 through the last

element of the array, which is

.

In the

 routine, two arrays called

 and

 are defined to contain five and

seven elements, respectively.

Inside the first

 call, a call is made to the

 function with the arguments

 and . This second argument specifies the number of elements contained in

. The

 function finds the minimum value in the array and the returned result of −37 is then

displayed. The second time the

 function is called,

 is passed, together with the

number of elements in that array. The result of 1 as returned by the function is then passed to the

 function to be displayed.

**Assignment Operators**

Study Program 7.11 and try to guess the output _before_ looking at the actual program results.

```
Program 7.11 Changing Array Elements in Functions
```

**Click here to view code image**

```
Program 7.11 Output
```

**Click here to view code image**

When you were examining Program 7.11, your attention surely must have been drawn to the following

statement:

The effect of the “times equals” operator (

) is to multiply the expression on the left side of the

operator by the expression on the right side of the operator and _to store the result back into the_

_variable on the left side of the operator_. So, the previous expression is equivalent to the following

statement:

Getting back to the main point to be made about the preceding program, you might have realized by

now that the function

 actually _changes_ values inside the

 array. Isn’t

this a contradiction to what you learned before about a function not being able to change the value of

its arguments? Not really.

This program example points out one major distinction that must always be kept in mind when dealing

with array arguments: if a function changes the value of an array element, that change is made to the

original array that was passed to the function. This change remains in effect even after the function has

completed execution and has returned to the calling routine.

The reason an array behaves differently from a simple variable or an array element—whose value

_cannot_ be changed by a function—is worthy of explanation. As mentioned previously, when a

function is called, the values that are passed as arguments to the function are copied into the

corresponding formal parameters. This statement is still valid. However, when dealing with arrays,

the entire contents of the array are _not_ copied into the formal parameter array. Instead, the function

gets passed information describing _where_ in the computer’s memory the array is located. Any changes

made to the formal parameter array by the function are actually made to the original array passed to

the function, and not to a copy of the array. Therefore, when the function returns, these changes still

remain in effect.

Remember, the discussion about changing array values in a function applies only to entire arrays that

are passed as arguments, and not to individual elements, whose values are copied into the

corresponding formal parameters and, therefore, cannot be permanently changed by the function.

Chapter 10 discusses this concept in greater detail.

**Sorting Arrays**

To further illustrate the idea that a function can change values in an array passed as an argument, you

will develop a function to sort (rank) an array of integers. The process of sorting has always received

much attention by computer scientists, probably because sorting is an operation that is so commonly

performed. Many sophisticated algorithms have been developed to sort a set of information in the

least amount of time, using as little of the computer’s memory as possible. Because the purpose of this

book is not to teach such sophisticated algorithms, you develop a

 function that uses a fairly

straightforward algorithm to sort an array into _ascending order_. Sorting an array into ascending order

means rearranging the values in the array so that the elements progressively increase in value from the

smallest to the largest. By the end of such a sort, the minimum value is contained in the first location

of the array, whereas the maximum value is found in the last location of the array, with values that

progressively increase in between.

If you want to sort an array of _n_ elements into ascending order, you can do so by performing a

successive comparison of each of the elements of the array. You can begin by comparing the first

element in the array against the second. If the first element is greater in value than the second, you

simply “swap” the two values in the array; that is, exchange the values contained in these two

locations.

Next, compare the first element in the array (which you now know is less than the second) against the

third element in the array. Once again, if the first value is greater than the third, you exchange these

two values. Otherwise, you leave them alone. Now, you have the smallest of the first three elements

contained in the first location of the array.

If you repeat the previous process for the remaining elements in the array—comparing the first

element against each successive element and exchanging their values if the former is larger than the

latter—the smallest value of the entire array is contained in the first location of the array by the end of

the process.

If you now did the same thing with the second element of the array, that is, compare it against the third

element, then against the fourth, and so on; and if you exchange any values that are out of order, you

end up with the next smallest value contained in the second location of the array when the process is

complete.

It should now be clear how you can go about sorting the array by performing these successive

comparisons and exchanges as needed. The process stops after you have compared the next-to-last

element of the array against the last and have interchanged their values if required. At that point, the

entire array has been sorted into ascending order.

The following algorithm gives a more concise description of the preceding sorting process. This

algorithm assumes that you are sorting an array _a_ of _n_ elements.

**Simple Exchange Sort Algorithm**

**Step 1.** Set _i_ to 0.

**Step 2.** Set _j_ to _i_ + 1.

**Step 3.** If _a[i]_ > _a[j]_, exchange their values.

**Step 4.** Set _j_ to _j_ + 1. If _j_ < _n_, go to step 3.

**Step 5.** Set _i_ to _i_ + 1. If _i_ < _n_ - 1, go to step 2.

**Step 6.**_a_ is now sorted in ascending order.

Program 7.12 implements the preceding algorithm in a function called

, which takes two

arguments: the array to be sorted and the number of elements in the array.

```
Program 7.12 Sorting an Array of Integers into Ascending Order
```

**Click here to view code image**

```
Program 7.12 Output
```

**Click here to view code image**

The

 function implements the algorithm as a set of nested

 loops. The outermost loop

sequences through the array from the first element through the next-to-last element (

). For

each such element, a second

 loop is entered, which starts from the element after the one currently

selected by the outer loop and ranges through the last element of the array.

If the elements are out of order (that is, if

 is greater than

), the elements are switched.

The variable

 is used as a temporary storage place while the switch is being made.

When both

 loops are finished, the array has been sorted into ascending order. Execution of the

function is then complete.

In the

 routine,

 is defined and initialized to 16 integer values. The program then

displays the values of the array at the terminal and proceeds to call the

 function, passing as

arguments

 and

, the number of elements in

. After the function returns, the program

once again displays the values contained in

. As you can see from the output, the function

successfully sorted the array into ascending order.

The

 function shown in Program 7.12 is fairly simple. The price that must be paid for such a

simplistic approach is one of execution time. If you have to sort an extremely large array of values

(arrays containing thousands of elements, for example), the

 routine as you have implemented

it here could take a considerable amount of execution time. If this happened, you would have to resort

to one of the more sophisticated algorithms. _The Art of Computer Programming, Volume 3, Sorting_

_and Searching_ (Donald E. Knuth, Addison-Wesley) is a classic reference source for such

algorithms.2

2. _There is also a function called_`qsort()`_in the standard C library that can be used to sort an array containing any data_

_type. However, before you use it, you need to understand pointers to functions, which are discussed in __Chapter 10__._

**Multidimensional Arrays**

A multidimensional array element can be passed to a function just as any ordinary variable or single-

dimensional array element can. So the statement

calls the

 function, passing the value contained in

 as the

argument.

An entire multidimensional array can be passed to a function in the same way that a single-

dimensional array can: You simply list the name of the array. For example, if the matrix

 is declared to be a two-dimensional array of integers, the C statement

**Click here to view code image**

can be used to invoke a function that multiplies each element in the matrix by the value of

. This implies, of course, that the function itself can change the values contained inside

the

 array. The discussion of this topic for single-dimensional arrays also

applies here: An assignment made to any element of the formal parameter array inside the function

makes a permanent change to the array that was passed to the function.

When declaring a single-dimensional array as a formal parameter inside a function, you learned that

the actual dimension of the array is not needed; simply use a pair of empty brackets to inform the C

compiler that the parameter is, in fact, an array. This does not totally apply in the case of

multidimensional arrays. For a two-dimensional array, the number of rows in the array can be

omitted, but the declaration _must_ contain the number of columns in the array. So the declarations

**Click here to view code image**

and

are both valid declarations for a formal parameter array called

 containing 100

rows by 50 columns; but the declarations

and

are not because the number of columns in the array _must_ be specified.

In Program 7.13, you define a function

, which multiplies a two-dimensional

integer array by a scalar integer value. Assume for purposes of this example that the array is

dimensioned 3 × 5. The

 routine calls the

 routine twice. After each

call, the array is passed to the

 routine to display the contents of the array. Pay

careful attention to the nested

 loops that are used in both

 and

 to sequence through each element of the two-dimensional array.

```
Program 7.13 Using Multidimensional Arrays and Functions
```

**Click here to view code image**

```
Program 7.13 Output
```

**Click here to view code image**

The

 routine defines the matrix

 and then calls the

function to display its initial values at the terminal. Inside the

 routine, notice

the nested

 statements. The first or outermost

 statement sequences through each row in the

matrix, so the value of the variable

 varies from  through . For each value of

, the

innermost

 statement is executed. This

 statement sequences through each column of the

particular row, so the value of the variable

 ranges from  through .

The

 statement displays the value contained in the specified row and column using the

format characters

 to ensure that the elements line up in the display. After the innermost

 loop

has finished execution—meaning that an entire row of the matrix has been displayed—a newline

character is displayed so that the next row of the matrix is displayed on the next line.

The first call to the

 function specifies that the

 array is to

be multiplied by 2. Inside the function, a simple set of nested

 loops is set up to sequence through

each element in the array. The element contained in

 is multiplied by the

value of

 in accordance with the use of the assignment operator

. After the function returns

to the

 routine, the

 function is once again called to display the

contents of the

 array. The program’s output verifies that each element in the

array has, in fact, been multiplied by 2.

The

 function is called a second time to multiply the now modified elements

of the

 array by −1. The modified array is then displayed by a final call to the

 function, and program execution is then complete.

**Multidimensional Variable-Length Arrays and Functions**

You can take advantage of the variable-length array feature in the C language and write functions that

can take multidimensional arrays of varying sizes. For example, Program 7.13 can be rewritten so that

the

 and

 functions can accept matrices containing any

number of rows and columns, which can be passed as arguments to the functions. See Program 7.14.

```
Program 7.14 Multidimensional Variable-Length Arrays
```

**Click here to view code image**

```
Program 7.14 Output
```

**Click here to view code image**

The function declaration for

 looks like this:

**Click here to view code image**

The rows and columns in the

,

, and

, must be listed as arguments _before_ the

matrix itself so that the compiler knows about these parameters before it encounters the declaration of

 in the argument list. If you try it this way instead:

**Click here to view code image**

you get an error from the compiler because it doesn’t know about

 and

 when it sees

them listed in the declaration of

.

As you can see, the output shown in Program 7.14 matches that shown in Program 7.13. Now, you

have two functions (

 and

) that you can use with

matrices of any size. This is one of the advantages of using variable-length arrays.

**Global Variables**

It is now time to tie together many of the principles you have learned in this chapter, as well as learn

some new ones. Take Program 6.7, which converted a positive integer to another base, and rewrite it

in function form. To do this, you must conceptually divide the program into logical segments. If you

glance back at that program, you see that this is readily accomplished simply by looking at the three

comment statements inside

. They suggest the three primary functions that the program is

performing: getting the number and base from the user, converting the number to the desired base, and

displaying the results.

You can define three functions to perform an analogous task. The first function you call is

. This function prompts the user to enter the number to be converted and

the base, and reads these values. Here, you make a slight improvement over what was done in

Program 6.7. If the user types in a value of base that is less than 2 or greater than 16, the program

displays an appropriate message at the terminal and sets the value of the base to 10. In this manner,

the program ends up redisplaying the original number to the user. (Another approach might be to let

the user reenter a new value for the base, but this is left as an exercise.)

The second function you call is

. This function takes the value as typed in by

the user and converts it to the desired base, storing the digits resulting from the conversion process

inside the

 array.

The third and final function you call is

. This function takes the

digits contained inside the

 array and displays them to the user in the correct

order. For each digit to be displayed, a lookup is made inside the

 array so that the

correct character is displayed for the corresponding digit.

The three functions that you define communicate with each other by means of _global variables_. As

noted previously, one of the fundamental properties of a local variable is that its value can be

accessed only by the function in which the variable is defined. As you might expect, this restriction

does not apply to global variables. That is, a global variable’s value can be accessed by _any_ function

in the program.

The distinguishing quality of a global variable declaration versus a local variable declaration is that

the former is made _outside_ of any function. This indicates its global nature—it does not belong to any

particular function. _Any_ function in the program can then access the value of that variable and can

change its value if desired.

In Program 7.15, four global variables are defined. Each of these variables is used by at least two

functions in the program. Because the baseDigits array and the variable nextDigit are used

exclusively by the function

, they are not defined as global

variables. Instead, these variables are locally defined within the function

.

The global variables are defined first in the program. Because they are not defined within any

particular function, these variables are global, which means that they can now be referenced by any

function in the program.

```
Program 7.15 Converting a Positive Integer to Another Base
```

**Click here to view code image**

```
Program 7.15 Output
```

**Click here to view code image**

```
100
8
Program 7.15 Output (Rerun)
```

**Click here to view code image**

```
1983
0
```

Notice how the wise choice of function names makes the operation of Program 7.15 clear. Spelled out

directly in the

 routine is the function of the program: to get a number and a base, convert the

number, and then display the converted number. The much-improved readability of this program over

the equivalent one from Chapter 6 is a direct result of the structuring of the program into separate

functions that perform small, well-defined tasks. Note that you do not even need comment statements

inside the

 routine to describe what the program is doing—the function names speak for

themselves.

The primary use of global variables is in programs in which many functions must access the value of

the same variable. Rather than having to pass the value of the variable to each individual function as

an argument, the function can explicitly reference the variable instead. There is a drawback with this

approach. Because the function explicitly references a particular global variable, the generality of the

function is somewhat reduced. So, every time that function is to be used, you must ensure that the

global variable exists, by its particular name.

For example, the

 function of Program 7.15 succeeds in converting only a

number that is stored in the variable

 to a base as specified by the value of the

variable

. Furthermore, the variable

 and the array

 must be

defined. A far more flexible version of this function would allow the arguments to be passed to the

function.

Although the use of global variables can reduce the number of arguments that need to be passed to a

function, the price that must be paid is reduced function generality and, in some cases, reduced

program readability. This issue of program readability stems from the fact that if you use global

variables, the variables that are used by a particular function are not evident simply by examining the

function’s header. Also, a call to the particular function does not indicate to the reader what types of

parameters the function needs as inputs or produces as outputs.

Some programmers adopt the convention of prefixing all global variable names with the letter “g”.

For example, their variable declarations for Program 7.15 might look like this:

**Click here to view code image**

The reason for adopting such a convention is that it becomes easier to pick out a global variable from

a local one when reading through a program. For example, the statement

**Click here to view code image**

implies that

 is a local variable and

 is a global one. This tells the

reader of this line about the scope of these variables and where to look for their declarations.

One final thing about global variables. They do have default initial values: zero. So, in the global

declaration

all 100 elements of the

 array are set to zero when the program begins execution.

So remember that although global variables have default initial values of zero, local variables have

no default initial value and so must be explicitly initialized by the program.

**Automatic and Static Variables**

When you normally declare a local variable inside a function, as in the declaration of the variables

 and

 in your

 function

**Click here to view code image**

you are declaring _automatic_ local variables. Recall that the keyword

 can, in fact, precede the

declaration of such variables, but is optional because it is the default case. An automatic variable is,

in a sense, actually created each time the function is called. In the preceding example, the local

variables

 and

 are created whenever the

 function is called. As

soon as the

 function is finished, these local variables “disappear.” This process

happens automatically, hence the name automatic variables.

Automatic local variables can be given initial values, as is done with the values of

 and

, previously. In fact, any valid C expression can be specified as the initial value for a simple

automatic variable. The value of the expression is calculated and assigned to the automatic local

variable _each_ time the function is called. And because an automatic variable disappears after the

function completes execution, the value of that variable disappears along with it. In other words, the

value an automatic variable has when a function finishes execution is _guaranteed_ not to exist the next

time the function is called.

If you place the word

 in front of a variable declaration, you are in an entirely new ballgame.

The word

 in C refers not to an electric charge, but rather to the notion of something that has

no movement. This is the key to the concept of a static variable—it does _not_ come and go as the

function is called and returns. This implies that the value a static variable has upon leaving a function

is the same value that variable will have the next time the function is called.

Static variables also differ with respect to their initialization. A static, local variable is initialized

only _once_ at the start of overall program execution—and not each time that the function is called.

Furthermore, the initial value specified for a static variable _must_ be a simple constant or constant

expression. Static variables also have default initial values of zero, unlike automatic variables, which

have no default initial value.

In the function

, which is defined as follows:

the value of

 is initialized to 100 only once when program execution begins. To set its

value to 100 each time the function is executed, an explicit assignment statement is needed, as in

Of course, reinitializing

 this way defeats the purpose of using a

 variable in

the first place.

Program 7.16 should help make the concepts of automatic and static variables a bit clearer.

```
Program 7.16 Illustrating Static and Automatic Variables
```

**Click here to view code image**

```
Program 7.16 Output
```

**Click here to view code image**

Inside the

 function, two local variables are declared. The first variable, called

, is an

 variable of type

 with an initial value of . The second variable,

called

, is a static variable, also of type

 and also with an initial value of . The

function calls the

 routine to display the values of these two variables. After this, the

variables are each incremented by , and execution of the function is then complete.

The

 routine sets up a loop to call the

 function five times. The output

from Program 7.16 points out the difference between the two variable types. The value of the

 variable is listed as  for each line of the display. This is because its value is set to

each time the function is called. On the other hand, the output shows the value of the static variable

steadily increasing from  through . This is because its value is set equal to  only once—when

program execution begins—and because its value is retained from one function call to the next.

The choice of whether to use a static variable or automatic variable depends upon the intended use of

the variable. If you want the variable to retain its value from one function call to the next (for

example, consider a function that counts the number of times that it is called), use a static variable.

Also, if your function uses a variable whose value is set once and then never changes, you might want

to declare the variable

, as it saves the inefficiency of having the variable reinitialized each

time that the function is called. This efficiency consideration is even more important when dealing

with arrays.

From the other direction, if the value of a local variable must be initialized at the beginning of each

function call, an automatic variable seems the logical choice.

**Recursive Functions**

The C language supports a capability known as _recursive_ function. Recursive functions can be

effectively used to succinctly and efficiently solve problems. They are commonly used in applications

in which the solution to a problem can be expressed in terms of successively applying the same

solution to subsets of the problem. One example might be in the evaluation of expressions containing

nested sets of parenthesized expressions. Other common applications involve the searching and

sorting of data structures called _trees_ and _lists_.

Recursive functions are most commonly illustrated by an example that calculates the factorial of a

number. Recall that the factorial of a positive integer _n_, written _n_!, is simply the product of the

successive integers 1 through _n_. The factorial of 0 is a special case and is defined equal to 1. So 5! is

calculated as follows:

**Click here to view code image**

And 6! is calculated like so:

**Click here to view code image**

Comparing the calculation of 6! to the calculation of 5!, observe that the former is equal to 6 times the

latter; that is, 6! = 6 × 5!. In the general case, the factorial of any positive integer _n_ greater than zero

is equal to _n_ multiplied by the factorial of _n_ - 1:

The expression of the value of _n!_ in terms of the value of _(n-1)!_ is called a _recursive_ definition

because the definition of the value of a factorial is based on the value of another factorial. In fact, you

can develop a function that calculates the factorial of an integer  according to this recursive

definition. Such a function is illustrated in Program 7.17.

```
Program 7.17 Calculating Factorials Recursively
```

**Click here to view code image**

```
Program 7.17 Output
```

The fact that the

 function includes a call to itself makes this function recursive.

When the function is called to calculate the factorial of 3, the value of the formal parameter  is set to

. Because this value is not zero, the following program statement

is executed, which, given the value of , is evaluated as

This expression specifies that the

 function is to be called, this time to calculate the

factorial of 2. Therefore, the multiplication of 3 by this value is left pending while

 is calculated.

Even though you are again calling the same function, you should conceptualize this as a call to a

separate function. Each time any function is called in C—be it recursive or not—the function gets its

own set of local variables and formal parameters with which to work. Therefore, the local variable

 and the formal parameter  that exist when the

 function is called to

calculate the factorial of 3 are distinct from the variable

 and the parameter  when the

function is called to calculate the factorial of 2.

With the value of  equal to 2, the

 function executes the statement

which is evaluated as

Once again, the multiplication of 2 by the factorial of 1 is left pending while the

function is called to calculate the factorial of 1.

With the value of  equal to , the

 function once again executes the statement

which is evaluated as

When the

 function is called to calculate the factorial of 0, the function sets the value

of

 to  and _return_, thus initiating the evaluation of all of the pending expressions. So the

value of

, or 1, is returned to the calling function (which happens to be the

 function), multiplied by 1, and assigned to

. This value of , which

represents the value of

, is then returned back to the calling function (once again

the

 function) where it is multiplied by 2, stored into

, and returned as the

value of

. Finally, the returned value of 2 is multiplied by 3, thus completing the

pending calculation of

. The resulting value of 6 is returned as the final result of

the call to the

 function, to be displayed by the

 function.

In summary, the sequence of operations that is performed in the evaluation of

 can

be conceptualized as follows:

**Click here to view code image**

It might be a good idea for you to trace through the operation of the

 function with a

pencil and paper. Assume that the function is initially called to calculate the factorial of 4. List the

values of  and

 at each call to the

 function.

This discussion concludes this chapter on functions and variables. The program function is a

powerful tool in the C programming language. Enough cannot be said about the critical importance of

structuring a program in terms of small, well-defined functions. Functions are used heavily throughout

the remainder of this book. At this point, you should review any topics covered in this chapter that

still seem unclear. Working through the following exercises will also help reinforce the topics that

have been discussed.

**Exercises**

**1.** Type in and run the 17 programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** Modify Program 7.4 so the value of

 is returned by the function. Then

go back to Program 4.5 and change that program so that it calls the new version of the

 function.

**3.** Modify Program 7.8 so that the value of

 is passed as an argument to the function.

Try experimenting with different values of

 to see the effect that it has on the value of

the square root.

**4.** Modify Program 7.8 so that the value of

 is printed each time through the

 loop.

Notice how quickly the value of

 converges to the square root. What conclusions can

you reach about the number of iterations through the loop, the number whose square root is

being calculated, and the value of the initial guess?

**5.** The criteria used for termination of the loop in the

 function of Program 7.8

is not suitable for use when computing the square root of very large or very small numbers.

Rather than comparing the _difference_ between the value of  and the value of

, the

program should compare the _ratio_ of the two values to 1. The closer this ratio gets to 1, the

more accurate the approximation of the square root.

Modify Program 7.8 so this new termination criteria is used.

**6.** Modify Program 7.8 so that the

 function accepts a double precision

argument and returns the result as a double precision value. Be certain to change the value of

the variable

 to reflect the fact that double precision variables are now being used.

**7.** Write a function that raises an integer to a positive integer power. Call the function

 taking two integer arguments  and . Have the function return a

, which represents the results of calculating n.

**8.** An equation of the form

is known as a _quadratic_ equation. The values of _a_, _b_, and _c_ in the preceding example represent

constant values. So

represents a quadratic equation where _a_ = 4, _b_ = −17, and _c_ = −15. The values of _x_ that satisfy a

particular quadratic equation, known as the _roots_ of the equation, can be calculated by

substituting the values of _a_, _b_, and _c_ into the following two formulas:

If the value of _b_2−4_ac_, called the _discriminant_, is less than zero, the roots of the equation, _x_1

and _x_2, are imaginary numbers.

Write a program to solve a quadratic equation. The program should allow the user to enter the

values for _a_, _b_, and _c_. If the discriminant is less than zero, a message should be displayed that

the roots are imaginary; otherwise, the program should then proceed to calculate and display the

two roots of the equation. (_Note:_ Be certain to make use of the

 function that

you developed in this chapter.)

**9.** The least common multiple (_lcm_) of two positive integers _u_ and _v_ is the smallest positive

integer that is evenly divisible by both _u_ and _v_. Thus, the _lcm_ of 15 and 10, written _lcm_ (15,

10), is 30 because 30 is the smallest integer divisible by both 15 and 10. Write a function

 that takes two integer arguments and returns their _lcm_. The

 function should

calculate the least common multiple by calling the

 function from Program 7.6 in

accordance with the following identity:

**Click here to view code image**

```
lcm (u, v) = uv / gcd (u, v)        u, v >= 0
```

**10.** Write a function

 that returns 1 if its argument is a prime number and returns 0

otherwise.

**11.** Write a function called

 that takes two arguments: an integer array and the

number of elements in the array. Have the function return as its result the sum of the elements in

the array.

**12.** A matrix _M_ with _i_ rows, _j_ columns can be _transposed_ into a matrix _N_ having _j_ rows and _i_

columns by simply setting the value of _N__a,b_ equal to the value of _M__b,a_ for all relevant values of

_a_ and _b_.

**a.** Write a function

 that takes as an argument a 4 × 5 matrix and a 5 ×

4 matrix. Have the function transpose the 4 × 5 matrix and store the results in the 5 × 4

matrix. Also write a

 routine to test the function.

**b.** Using variable-length arrays, rewrite the

 function developed in

exercise 12a to take the number of rows and columns as arguments, and to transpose the

matrix of the specified dimensions.

**13.** Modify the

 function from Program 7.12 to take a third argument indicating whether

the array is to be sorted in ascending or descending order. Then modify the

 algorithm

to correctly sort the array into the indicated order.

**14.** Rewrite the functions developed in the last four exercises to use global variables instead of

arguments. For example, the preceding exercise should now sort a globally defined array.

**15.** Modify Program 7.14 so that the user is asked again to type in the value of the base if an

invalid base is entered. The modified program should continue to ask for the value of the base

until a valid response is given.

**16.** Modify Program 7.14 so that the user can convert any number of integers. Make provision for

the program to terminate when a zero is typed in as the value of the number to be converted.

## 8. Working with Structures

Chapter 6, “Working with Arrays,” introduced the array that permits you to group elements of the

same type into a single logical entity. To reference an element in the array, all that is necessary is that

the name of the array be given together with the appropriate subscript.

The C language provides another tool for grouping elements together. This falls under the name of

_structures_ and forms the basis for the discussions in this chapter. As you will see, the structure is a

powerful concept that you will use in many C programs that you develop.

This chapter will introduce several key aspects of structures, including

 Defining structures

 Passing structures to functions

 Arrays of structures

 Structures of arrays

**The Basics of Structures**

Suppose you want to store a date—for example 9/25/15—inside a program, perhaps to be used for

the heading of some program output, or even for computational purposes. A natural method for storing

the date is to simply assign the month to an integer variable called

, the day to an integer

variable called

, and the year to an integer variable called

. So the statements

**Click here to view code image**

work just fine. This is a totally acceptable approach. But suppose your program also needs to store

the date of purchase of a particular item, for example. You can go about the same procedure of

defining three more variables such as

,

, and

.

Whenever you need to use the purchase date, these three variables could then be explicitly accessed.

Using this method, you must keep track of three separate variables for each date that you use in the

program—variables that are logically related. It would be much better if you could somehow group

these sets of three variables together. This is precisely what the structure in C allows you to do.

**A Structure for Storing the Date**

You can define a structure called

 in the C language that consists of three components that

represent the month, day, and year. The syntax for such a definition is rather straightforward, as

follows:

The

 structure just defined contains three integer _members_ called

,

, and

. The

definition of

 in a sense defines a new type in the language in that variables can subsequently be

declared to be of type

, as in the declaration

You can also declare a variable

 to be of the same type by a separate declaration,

such as

Or, you can simply include the two declarations on the same line, as in

**Click here to view code image**

Unlike variables of type

,

, or

, a special syntax is needed when dealing with

structure variables. A member of a structure is accessed by specifying the variable name, followed by

a period, and then the member name. For example, to set the value of the

 in the variable

to

, you write

Note that there are no spaces permitted between the variable name, the period, and the member name.

To set the

 in

 to

, the expression

can be used. Finally, to test the value of

 to see if it is equal to

, a statement such as

does the trick.

Try to determine the effect of the following statement.

**Click here to view code image**

Program 8.1 incorporates the preceding discussions into an actual C program.

```
Program 8.1 Illustrating a Structure
```

**Click here to view code image**

```
Program 8.1 Output
```

The first statement inside

 defines the structure called

 to consist of three integer

members called

,

, and

. In the second statement, the variable

 is declared to

be of type

. The first statement simply defines what a

 structure looks like to

the C compiler and causes no storage to be reserved inside the computer. The second statement

declares a variable to be of type

 and, therefore, _does_ cause memory to be reserved

for storing the three integer values of the variable

. Be certain you understand the difference

between defining a structure and declaring variables of the particular structure type.

After

 has been declared, the program then proceeds to assign values to each of the three

members of

, as depicted in Figure 8.1.

Figure 8.1 Assigning values to a structure variable.

After the assignments have been made, the values contained inside the structure are displayed by an

appropriate

 call. The remainder of

 divided by 100 is calculated prior to

being passed to the

 function so that just 15 is displayed for the year. Recall that the

format characters

 are used to specify that two integer digits are to be displayed with zero fill.

This ensures that you would see the proper display for the last two digits of the year if you had a year

ending between 01 and 09.

**Using Structures in Expressions**

When it comes to the evaluation of expressions, structure members follow the same rules as ordinary

variables do in the C language. So division of an integer structure member by another integer is

performed as an integer division, as in

**Click here to view code image**

Suppose you want to write a simple program that accepts today’s date as input and displays

tomorrow’s date to the user. Now, at first glance, this seems a perfectly simple task to perform. You

can ask the user to enter today’s date and then proceed to calculate tomorrow’s date by a series of

statements, such as

**Click here to view code image**

Of course, the preceding statements work just fine for the majority of dates, but the following two

cases are not properly handled:

**1.** If today’s date falls at the end of a month.

**2.** If today’s date falls at the end of a year (that is, if today’s date is December 31).

One way to determine easily if today’s date falls at the end of a month is to set up an array of integers

that corresponds to the number of days in each month. A lookup inside the array for a particular month

then gives the number of days in that month. So the statement

**Click here to view code image**

defines an array called

 containing 12 integer elements. For each month , the value

contained in

 corresponds to the number of days in that particular month.

Therefore, the number of days in April, which is the fourth month of the year, is given by

, which is equal to 30. (You could define the array to contain 13 elements, with

 corresponding to the number of days in month . Access into the array could

then be made directly based on the month number, rather than on the month number minus 1. The

decision of whether to use 12 or 13 elements in this case is strictly a matter of personal preference.)

If it is determined that today’s date falls at the end of the month, you can calculate tomorrow’s date by

simply adding 1 to the month number and setting the value of the day equal to .

To solve the second problem mentioned earlier, you must determine if today’s date is at the end of a

month and if the month is 12. If this is the case, then tomorrow’s day and month must be set equal to

and the year appropriately incremented by 1.

Program 8.2 asks the user to enter today’s date, calculates tomorrow’s date, and displays the results.

```
Program 8.2 Determining Tomorrow’s Date
```

**Click here to view code image**

```
Program 8.2 Output
```

**Click here to view code image**

```
12 17 2013
Program 8.2 Output (Rerun)
```

**Click here to view code image**

```
12 31 2014
Program 8.2 Output (Second Rerun)
```

**Click here to view code image**

```
2 28 2012
```

If you look at the program’s output, you quickly notice that there seems to be a mistake somewhere:

The day after February 28, 2012 is listed as March 1, 2012 and _not_ as February 29, 2012. The

program forgot about leap years! You fix this problem in the following section. First, you need to

analyze the program and its logic.

After the

 structure is defined, two variables of type

,

 and

,

are declared. The program then asks the user to enter today’s date. The three integer values that are

entered are stored into

,

, and

, respectively. Next, a test

is made to determine if the day is at the end of the month, by comparing

 to

. If it is not the end of the month, tomorrow’s date is

calculated by simply adding 1 to the day and setting tomorrow’s month and year equal to today’s

month and year.

If today’s date does fall at the end of the month, another test is made to determine if it is the end of the

year. If the month equals 12, meaning that today’s date is December 31, tomorrow’s date is set equal

to January 1 of the next year. If the month does not equal 12, tomorrow’s date is set to the first day of

the following month (of the same year).

After tomorrow’s date has been calculated, the values are displayed to the user with an appropriate

 statement call, and program execution is complete.

**Functions and Structures**

Now, you can return to the problem that was discovered in the previous program. Your program

thinks that February always has 28 days, so naturally when you ask it for the day after February 28, it

always displays March 1 as the answer. You need to make a special test for the case of a leap year. If

the year is a leap year, and the month is February, the number of days in that month is 29. Otherwise,

the normal lookup inside the

 array can be made.

A good way to incorporate the required changes into Program 8.2 is to develop a function called

 to determine the number of days in a month. The function would perform the

leap year test and the lookup inside the

 array as required. Inside the

routine, all that has to be changed is the

 statement, which compares the value of

 to

. Instead, you could now compare the value of

 to the value returned by your

 function.

Study Program 8.3 carefully to determine what is being passed to the

 function

as an argument.

```
Program 8.3 Revising the Program to Determine Tomorrow’s Date
```

**Click here to view code image**

```
Program 8.3 Output
```

**Click here to view code image**

```
2 28 2016
Program 8.3 Output (Rerun)
```

**Click here to view code image**

```
2 28 2014
```

The first thing that catches your eye in the preceding program is the fact that the definition of the

 structure appears first and outside of any function. This makes the definition known throughout

the file. Structure definitions behave very much like variables—if a structure is defined within a

particular function, only that function knows of its existence. This is a _local_ structure definition. If you

define the structure outside of any function, that definition is _global_. A global structure definition

allows any variables that are subsequently defined in the program (either inside or outside of a

function) to be declared to be of that structure type.

Inside the

 routine, the prototype declaration

**Click here to view code image**

informs the C compiler that the

 function returns an integer value and takes a

single argument of type

.

Instead of comparing the value of

 against the value

, as was done in the preceding example, the statement

**Click here to view code image**

is used. As you can see from the function call, you are specifying that the structure

 is to be

passed as an argument. Inside the

 function, the appropriate declaration must be

made to inform the system that a structure is expected as an argument:

**Click here to view code image**

As with ordinary variables, and unlike arrays, any changes made by the function to the values

contained in a structure argument have no effect on the original structure. They affect only the copy of

the structure that is created when the function is called.

The

 function begins by determining if it is a leap year and if the month is

February. The former determination is made by calling another function called

.

You learn about this function shortly. From reading the

 statement

**Click here to view code image**

you can assume that the

 function returns

 if it is a leap year and returns

 if it is not a leap year. This is directly in line with our discussions of Boolean variables in

Chapter 5, “Making Decisions.” Recall that the standard header file

 defines the

values

,

, and

 for you, which is why this file is included at the beginning of

Program 8.3.

An interesting point to be made about the previous

 statement concerns the choice of the function

name

. This name makes the

 statement extremely readable and implies that the

function is returning some kind of yes/no answer.

Getting back to the program, if the determination is made that it is February of a leap year, the value

of the variable

 is set to 29; otherwise, the value of

 is found by indexing the

 array with the appropriate month. The value of

 is then returned to the

 routine, where execution is continued as in Program 8.2.

The

 function is straightforward enough—it simply tests the year contained in the

 structure given as its argument and returns

 if it is a leap year and

 if it is not.

As an exercise in producing a better-structured program, take the entire process of determining

tomorrow’s date and relegate it to a separate function. You can call the new function

 and have it take as its argument today’s date. The function then calculates

tomorrow’s date and _returns_ the new date back to us. Program 8.4 illustrates how this can be done in

C.

```
Program 8.4 Revising the Program to Determine Tomorrow’s Date, Version 2
```

**Click here to view code image**

```
Program 8.4 Output
```

**Click here to view code image**

```
2 28 2016
Program 8.4 Output (Rerun)
```

**Click here to view code image**

```
2 22 2015
```

Inside

, the statement

**Click here to view code image**

illustrates the ability to pass a structure to a function and to return one as well. The

function has the appropriate declaration to indicate that the function returns a value of type

. Inside the function is the same code that was included in the

 routine of Program 8.3.

The functions

 and

 remain unchanged from that program.

Make certain that you understand the hierarchy of function calls in the preceding program: The

 function calls

, which in turn calls

, which itself

calls the function

.

**A Structure for Storing the Time**

Suppose you have the need to store values inside a program that represents various times expressed

as hours, minutes, and seconds. Because you have seen how useful our

 structure has been in

helping you to logically group the day, month, and year, it seems only natural to use a structure that

you could call appropriately enough,

, to group the hours, minutes, and seconds. The structure

definition is straightforward enough, as follows:

Most computer installations choose to express the time in terms of a 24-hour clock, known as military

time. This representation avoids the hassle of having to qualify a time with a.m. or p.m. The hour

begins with 0 at 12 midnight and increases by 1 until it reaches 23, which represents 11:00 p.m. So,

for example, 4:30 means 4:30 a.m., whereas 16:30 represents 4:30 p.m.; and 12:00 represents noon,

whereas 00:01 represents 1 minute after midnight.

Virtually all computers have a clock inside in the system that is always running. This clock is used for

such diversified purposes as informing the user of the current time, causing certain events to occur or

programs to be executed at specific times, or recording the time that a particular event occurs. One or

more computer programs are usually associated with the clock. One of these programs might be

executed every second, for example, to update the current time that is stored somewhere in the

computer’s memory.

Suppose you want to mimic the function of the program described previously—namely, to develop a

program that updates the time by one second. If you think about this for a second (pun intentional), you

realize that this problem is quite analogous to the problem of updating the date by one day.

Just as finding the next day had some special requirements, so does the process of updating the time.

In particular, these special cases must be handled:

**1.** If the number of seconds reaches 60, the seconds must be reset to 0 and the minutes increased

by 1.

**2.** If the number of minutes reaches 60, the minutes must be reset to 0 and the hour increased by 1.

**3.** If the number of hours reaches 24, the hours, minutes, and seconds must be reset to 0.

Program 8.5 uses a function called

, which takes as its argument the current time

and returns a time that is one second later.

```
Program 8.5 Updating the Time by One Second
```

**Click here to view code image**

```
Program 8.5 Output
```

**Click here to view code image**

```
12:23:55
Program 8.5 Output (Rerun)
```

**Click here to view code image**

```
16:12:59
Program 8.5 Output (Second Rerun)
```

**Click here to view code image**

```
23:59:59
```

The

 routine asks the user to enter in the time. The

 call uses the format string

to read the data. Specifying a nonformat character, such as

, in a format string signals to the

 function that the particular character is expected as input. Therefore, the format string

listed in Program 8.5 specifies that three integer values are to be input—the first separated from the

second by a colon, and the second separated from the third by a colon. In Chapter 15, “Input and

Output Operations in C,” you learn how the

 function returns a value that can be tested to

determine if the values were entered in the correct format.

After the time has been entered, the program calls the

 function, passing along the

 as the argument. The result returned by the function is assigned to the

 variable

, which is then displayed with an appropriate

 call.

The

 function begins execution by “bumping” the time in

 by one second. A test

is then made to determine if the number of seconds has reached 60. If it has, the seconds are reset to 0

and the minutes are increased by 1. Another test is then made to see if the number of minutes has now

reached 60, and if it has, the minutes are reset to 0 and the hour is increased by 1. Finally, if the two

preceding conditions are satisfied, a test is then made to see if the hour is equal to 24; that is, if it is

precisely midnight. If it is, the hour is reset to 0. The function then returns the value of

, which

contains the updated time, back to the calling routine.

**Initializing Structures**

Initializing structures is similar to initializing arrays—the elements are simply listed inside a pair of

braces, with each element separated by a comma.

To initialize the

 structure variable

 to July 2, 2015, the statement

**Click here to view code image**

can be used. The statement

**Click here to view code image**

defines the

 variable

 and sets its value to 3:29:55 a.m. As with other

variables, if

 is a local structure variable, it is initialized each time the function is

entered. If the structure variable is made static (by placing the keyword

 in front of it), it is

only initialized once at the start of program execution. In either case, the initial values listed inside

the curly braces must be constant expressions.

As with the initialization of an array, fewer values might be listed than are contained in the structure.

So the statement

**Click here to view code image**

sets

 to

 and

 to

 but gives no initial value to

. In such a case, its default initial value is undefined.

You can also specify the member names in the initialization list. In that case, the general format is

This method enables you to initialize the members in any order, or to only initialize specified

members. For example,

**Click here to view code image**

sets the

 variable to the same initial values as shown in the previous example. The statement

**Click here to view code image**

sets just the

 member of the

 structure variable

 to

.

**Compound Literals**

You can assign one or more values to a structure in a single statement using what is known as

_compound literals_. For example, assuming that

 has been previously declared as a

 variable, the assignment of the members of

 as shown in Program 8.1 can also be done

in a single statement as follows:

**Click here to view code image**

Note that this statement can appear anywhere in the program; it is not a declaration statement. The

type cast operator is used to tell the compiler the type of the expression, which in this case is

, and is followed by the list of values that are to be assigned to the members of the

structure, in order. These values are listed in the same way as if you were initializing a structure

variable.

You can also specify values using the .`member` notation like this:

**Click here to view code image**

The advantage of using this approach is that the arguments can appear in any order. Without explicitly

specifying the member names, they must be supplied in the order in which they are defined in the

structure.

The following example shows the

 function from Program 8.4 rewritten to take

advantage of compound literals:

**Click here to view code image**

Whether you decide to use compound literals in your programs is up to you. In this case, the use of

compound literals makes the

 function easier to read.

Compound literals can be used in other places where a valid structure expression is allowed. This is

a perfectly valid, albeit totally impractical example of such a use:

**Click here to view code image**

The

 function expects an argument of type

, which is precisely the

type of compound literal that is supplied as the argument to the function.

**Arrays of Structures**

You have seen how useful the structure is in enabling you to logically group related elements together.

With the

 structure, for instance, it is only necessary to keep track of one variable, instead of

three, for each time that is used by the program. So, to handle 10 different times in a program, you

only have to keep track of 10 different variables, instead of 30.

An even better method for handling the 10 different times involves the combination of two powerful

features of the C programming language: structures and arrays. C does not limit you to storing simple

data types inside an array; it is perfectly valid to define an _array of structures_. For example,

**Click here to view code image**

defines an array called

, which consists of 10 elements. Each element inside the

array is defined to be of type

. Similarly, the definition

defines the array

 to contain 15 elements of type

. Referencing a

particular structure element inside the array is quite natural. To set the second birthday inside the

 array to August 8, 1986, the sequence of statements

**Click here to view code image**

works just fine. To pass the entire

 structure contained in

 to a function

called

, the array element is specified:

As is to be expected, the

 function declaration must specify that an argument of type

 is expected:

**Click here to view code image**

Initialization of arrays containing structures is similar to initialization of multidimensional arrays. So

the statement

**Click here to view code image**

sets the first three times in the array

 to 12:00:00, 12:30:00, and 13:15:00. The inner pairs

of braces are optional, meaning that the preceding statement can be equivalently expressed as

**Click here to view code image**

The following statement

initializes just the third element of the array to the specified value, whereas the statement

**Click here to view code image**

sets just the hours and minutes of the second element of the

 array to

 and

,

respectively.

Program 8.6 sets up an array of time structures called

. The program then calls your

 function from Program 8.5.

In Program 8.6, an array called

 is defined to contain five different times. The elements

in this array are assigned initial values that represent the times 11:59:59, 12:00:00, 1:29:59,

23:59:59, and 19:12:27, respectively. Figure 8.2 can help you to understand what the

array actually looks like inside the computer’s memory. A particular

 structure stored in the

 array is accessed by using the appropriate index number 0–4. A particular member

(

,

, or

) is then accessed by appending a period followed by the member

name.

Figure 8.2 The array

 in memory.

For each element in the

 array, Program 8.6 displays the time as represented by that

element, calls the

 function from Program 8.5, and then displays the updated time.

```
Program 8.6 Illustrating Arrays of Structures
```

**Click here to view code image**

```
Program 8.6 Output
```

**Click here to view code image**

The concept of an array of structures is a very powerful and important one in C. Make certain you

understand it fully before you move on.

**Structures Containing Structures**

C provides you with an enormous amount of flexibility in defining structures. For instance, you can

define a structure that itself contains other structures as one or more of its members, or you can define

structures that contain arrays.

You have seen how it is possible to logically group the month, day, and year into a structure called

 and how to group the hour, minutes, and seconds into a structure called

. In some

applications, you might have the need to logically group both a date and a time together. For example,

you might need to set up a list of events that are to occur at a particular date and time.

What the preceding discussion implies is that you want to have a convenient means for associating

_both_ the date and the time together. You can do this in C by defining a new structure, called, for

example,

, which contains as its members two elements: the date and the time.

The first member of this structure is of type

 and is called

. The second

member of the

 structure is of type

 and is called

. This

definition of a

 structure requires that a

 structure and a

 structure have

been previously defined to the compiler.

Variables can now be defined to be of type

, as in

To reference the

 structure of the variable

, the syntax is the same:

So, you could call your

 function with this date as the argument and assign the result

back to the same place by a statement such as

**Click here to view code image**

You can do the same type of thing with the

 structure contained within your

structure:

**Click here to view code image**

To reference a particular member _inside_ one of these structures, a period followed by the member

name is tacked on the end:

This statement sets the

 of the

 structure contained within

 to October, and the

statement

adds one to the

 contained within the

 structure.

The

 variable can be initialized in the expected manner:

**Click here to view code image**

This sets the date in the variable

 to February 1, 2015, and sets the time to 3:30:00.

Of course, you can use members’ names in the initialization, as in

**Click here to view code image**

Naturally, it is possible to set up an array of

 structures, as is done with the following

declaration:

**Click here to view code image**

The array

 is declared to contain 100 elements of type

. The

fourth

 contained within the array is referenced in the usual way as

,

and the _i_th date in the array can be sent to your

 function as follows:

**Click here to view code image**

To set the first time in the array to noon, the series of statements

**Click here to view code image**

can be used.

**Structures Containing Arrays**

As the heading of this section implies, it is possible to define structures that contain arrays as

members. One of the most common applications of this type is setting up an array of characters inside

a structure. For example, suppose you want to define a structure called

 that contains as its

members the number of days in the month as well as a three-character abbreviation for the month

name. The following definition does the job:

This sets up a

 structure that contains an integer member called

 and a

character member called

. The member

 is actually an array of three characters. You can

now define a variable to be of type

 in the normal fashion:

You can set the proper fields inside

 for January with the following sequence of statements:

**Click here to view code image**

Or, you can initialize this variable to the same values with the following statement:

**Click here to view code image**

To go one step further, you can set up 12-month structures inside an array to represent each month of

the year:

Program 8.7 illustrates the

 array. Its purpose is simply to set up the initial values inside the

array and then display these values at the terminal.

It might be easier for you to conceptualize the notation that is used to reference particular elements of

the

 array as defined in the program by examining Figure 8.3.

```
Program 8.7 Illustrating Structures and Arrays
```

**Click here to view code image**

```
Program 8.7 Output
```

**Click here to view code image**

Figure 8.3 The array

.

As you can see in Figure 8.3, the notation

refers to the _entire_

 structure contained in the first location of the

 array. The type of

this expression is

. Therefore, when passing

 to a function as an

argument, the corresponding formal parameter inside the function must be declared to be of type

.

Going one step further, the expression

refers to the

 member of the

 structure contained in

. The type

of this expression is

. The expression

references the three-character array called

 inside the

 structure of

. If

passing this expression as an argument to a function, the corresponding formal parameter is declared

to be an array of type

.

Finally, the expression

references the first character of the

 array contained in

 (the character

).

**Structure Variants**

You do have some flexibility in defining a structure. First, it is valid to declare a variable to be of a

particular structure type at the same time that the structure is defined. This is done simply by including

the variable name (or names) before the terminating semicolon of the structure definition. For

example, the statement

defines the structure

_and_ also declares the variables

 and

 to

be of this type. You can also assign initial values to the variables in the normal fashion. Thus,

defines the structure

 and the variable

 with initial values as indicated.

If all of the variables of a particular structure type are defined when the structure is defined, the

structure name can be omitted. So the statement

**Click here to view code image**

defines an array called

 to consist of 100 elements. Each element is a structure containing

three integer members:

,

, and

. Because you did not supply a name to the structure,

the only way to subsequently declare variables of the same type is by explicitly defining the structure

again.

You have seen how structures can be used to conveniently reference groups of data under a single

label. You’ve also seen in this chapter how easily you can define arrays of structures and work with

them with functions. In the next chapter, you learn how to work with arrays of characters, also known

as character strings. Before going on, try the following exercises.

**Exercises**

**1.** Type in and run the seven programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** In certain applications, particularly in the financial area, it is often necessary to calculate the

number of elapsed days between two dates. For example, the number of days between July 2,

2015, and July 16, 2015, is obviously 14. But how many days are there between August 8,

2014, and February 22, 2015? This calculation requires a bit more thought.

Luckily, a formula can be used to calculate the number of days between two dates. This is

affected by computing the value of _N_ for each of the two dates and then taking the difference,

where _N_ is calculated as follows:

**Click here to view code image**

where:

**Click here to view code image**

```
if  month <= 2
otherwise
if month <= 2
otherwise
```

As an example of applying the formula, to calculate the number of days between August 8,

2004, and February 22, 2005, you can calculate the values of _N_1 and _N_2 by substituting the

appropriate values into the preceding formula as shown:

**Click here to view code image**

So the number of days between the two dates is shown to be 202. The preceding formula is

applicable for any dates after March 1, 1900 (1 must be added to _N_ for dates from March 1,

1800, to February 28, 1900, and 2 must be added for dates between March 1, 1700, and

February 28, 1800).

Write a program that permits the user to type in two dates and then calculates the number of

elapsed days between the two dates. Try to structure the program logically into separate

functions. For example, you should have a function that accepts as an argument a

structure and returns the value of _N_ computed as shown previously. This function can then be

called twice, once for each date, and the difference taken to determine the number of elapsed

days.

**3.** Write a function

 that takes as its arguments two

 structures and returns

a

 structure that represents the elapsed time (in hours, minutes, and seconds) between the

two times. So the call

where

 represents 3:45:15 and

 represents 9:44:03, should return a

structure that represents 5 hours, 58 minutes, and 48 seconds. Be careful with times that cross

midnight.

**4.** If you take the value of _N_ as computed in exercise 2, subtract 621,049 from it, and then take that

result modulo 7, you get a number from 0 to 6 that represents the day of the week (Sunday

through Saturday, respectively) on which the particular day falls. For example, the value of _N_

computed for August 8, 2004, is 732,239 as derived previously. 732,239 − 621,049 gives

111,190, and 111,190 % 7 gives 2, indicating that this date falls on a Tuesday.

Use the functions developed in the previous exercise to develop a program that displays the day

of the week on which a particular date falls. Make certain that the program displays the day of

the week in English (such as “Monday”).

**5.** Write a function called

 that takes as its argument a

structure as defined in this chapter. The function should call the

 function, and

if the time reaches midnight, the function should call the

 function to switch over

to the next day. Have the function return the updated

 structure.

**6.** Replace the

 function from Program 8.4 with the modified one that uses

compound literals as presented in the text. Run the program to verify its proper operation.

## 9. Character Strings

Now, you are ready to take a look at character strings in more detail. Data manipulation is the single-

most important function your programs will perform. Numbers, in their various data formats, only

cover half the story. You also need to deal with words, characters, and alphanumeric combinations of

the two. Although the C language does not have a string data type like many other languages, you’ve

already seen that a combination of the

 data type and arrays can cover what you need. In

addition, there are both library functions as well as routines you can write to manipulate string data.

This chapter covers the basics, including

 Understanding character arrays

 Employing variable-length character arrays

 Using escape characters

 Adding character arrays to structures

 Performing data operations on strings

**Revisiting the Basics of Strings**

You were first introduced to character strings in Chapter 2, “Compiling and Running Your First

Program,” when you wrote your first C program. In the statement

**Click here to view code image**

the argument that is passed to the

 function is the character string

**Click here to view code image**

The double quotation marks are used to delimit the character string, which can contain any

combinations of letters, numbers, or special characters, other than a double quotation mark. But as

you shall see shortly, it is even possible to include a double quotation mark inside a character string.

When introduced to the data type

, you learned that a variable that is declared to be of this type

can contain only a _single_ character. To assign a single character to such a variable, the character is

enclosed within a pair of single quotation marks. Thus, the assignment

has the effect of assigning the character

 to the variable

, assuming it has been

appropriately declared. In addition, you learned that there _is_ a distinction made between the single

quotation and double quotation marks, and that if

 is declared to be of type

, then the

statement

is incorrect. Be certain you remember that single quotation and double quotation marks are used to

create two different types of constants in C.

**Arrays of Characters**

If you want to be able to deal with variables that can hold more than a single character1, this is

precisely where the array of characters comes into play.

1. _Recall that the type_`wchar_t`_can be used for representing so-called wide characters, but that’s for handling a single_

_character from an international character set. The discussion here is about storing sequences of multiple characters._

In Program 6.6, you defined an array of characters called

 as follows:

**Click here to view code image**

Remembering that in the absence of a particular array size, the C compiler automatically computes the

number of elements in the array based upon the number of initializers, this statement reserves space in

memory for exactly six characters, as shown in Figure 9.1.

Figure 9.1 The array

 in memory.

To print out the contents of the array

, you ran through each element in the array and displayed it

using the

 format characters.

With this technique, you can begin to build an assortment of useful functions for dealing with

character strings. Some of the more commonly performed operations on character strings include

combining two character strings together (concatenation), copying one character string to another,

extracting a portion of a character string (substring), and determining if two character strings are

equal (that is, if they contain the same characters). Take the first mentioned operation, concatenation,

and develop a function to perform this task. You can define a call to your

 function as

follows:

**Click here to view code image**

where

 and

 represent the two character arrays that are to be concatenated and

 and

represent the number of characters in the respective arrays. This makes the function flexible enough

so that you can concatenate two character arrays of arbitrary length. The argument

represents the character array that is to be the destination of the concatenated character arrays

followed by

. See Program 9.1.

```
Program 9.1 Concatenating Character Arrays
```

**Click here to view code image**

```
Program 9.1 Output
```

The first

 loop inside the

 function copies the characters from the

 array into the

 array. This loop is executed

 times, which is the number of characters contained inside

the

 array.

The second

 loop copies

 into the

 array. Because

 was

 characters long,

copying into

 begins at

—the position immediately following the one

occupied by the last character of

. After this

 loop is done, the

 array contains the

 characters representing

 concatenated to the end of

.

Inside the

 routine, two

 arrays,

 and

, are defined. The first

array is initialized to the characters

,

,

,

, and

. This last character represents a

blank space and is a perfectly valid character constant. The second array is initially set to the

characters

,

,

,

,

, and

. A third character array,

, is defined with enough

space to hold

 concatenated to

, or 11 characters. It is not declared as a

 array because

its contents will be changed.

The function call

calls the

 function to concatenate the character arrays

 and

, with the destination

array

. The arguments 5 and 6 are passed to the function to indicate the number of characters in

and

, respectively.

After the

 function has completed execution and returns to

, a

 loop is set up

to display the results of the function call. The 11 elements of

 are displayed, and as you can see

from the program’s output, the

 function seems to be working properly. In the preceding

program example, it is assumed that the first argument to the

 function—the result array—

contains enough space to hold the resulting concatenated character arrays. Failure to do so can

produce unpredictable results when the program is run.

**Variable-Length Character Strings**

You can adopt a similar approach to that used by the

 function for defining other functions

to deal with character arrays. That is, you can develop a set of routines, each of which has as its

arguments one or more character arrays plus the number of characters contained in each such array.

Unfortunately, after working with these functions for a while, you will find that it gets a bit tedious

trying to keep track of the number of characters contained in each character array that you are using in

your program—especially if you are using your arrays to store character strings of varying sizes.

What you need is a method for dealing with character arrays without having to worry about precisely

how many characters you have stored in them.

There is such a method, and it is based upon the idea of placing a special character at the end of every

character string. In this manner, the function can then determine for itself when it has reached the end

of a character string after it encounters this special character. By developing all of your functions to

deal with character strings in this fashion, you can eliminate the need to specify the number of

characters that are contained inside a character string.

In the C language, the special character that is used to signal the end of a string is known as the _null_

character and is written as

. So, the statement

**Click here to view code image**

defines a character array called

 that contains _seven_ characters, the last of which is the null

character. (Recall that the backslash character

 is a special character in the C language and does

not count as a separate character; therefore,

 represents a single character in C.) The array

 is depicted in Figure 9.2.

Figure 9.2 The array

 with a terminating null character.

To begin with an illustration of how these _variable-length_ character strings are used, write a function

that counts the number of characters in a character string, as shown in Program 9.2. Call the function

 and have it take as its argument a character array that is terminated by the null

character. The function determines the number of characters in the array and returns this value back to

the calling routine. Define the number of characters in the array as the number of characters up to, but

not including, the terminating null character. So, the function call

**Click here to view code image**

should return the value  if

 is defined as follows:

**Click here to view code image**

```
Program 9.2 Counting the Characters in a String
```

**Click here to view code image**

```
Program 9.2 Output
```

The

 function declares its argument as a

 array of characters because it is

not making any changes to the array, merely counting its size.

Inside the

 function, the variable

 is defined and its value set to . The

program then enters a

 loop to sequence through the

 array until the null character is

reached. When the function finally hits upon this character, signaling the end of the character string,

the

 loop is exited and the value of

 is returned. This value represents the number of

characters in the string, excluding the null character. You might want to trace through the operation of

this loop on a small character array to verify that the value of

 when the loop is exited is in

fact equal to the number of characters in the array, excluding the null character.

In the

 routine, three character arrays,

,

, and

, are defined. The

 function call displays the results of calling the

 function for each of

these three character arrays.

**Initializing and Displaying Character Strings**

Now, it is time to go back to the

 function developed in Program 9.1 and rewrite it to

work with variable-length character strings. Obviously, the function must be changed somewhat

because you no longer want to pass as arguments the number of characters in the two arrays. The

function now takes only three arguments: the two character arrays to be concatenated and the

character array in which to place the result.

Before delving into this program, you should first learn about two nice features that C provides for

dealing with character strings.

The first feature involves the initialization of character arrays. C permits a character array to be

initialized by simply specifying a constant character string rather than a list of individual characters.

So, for example, the statement

can be used to set up an array of characters called

 with the initial characters ’H’, ’e’, ’l’, ’l’,

’o’, ’!’ and ’\0’, respectively. You can also omit the braces when initializing character arrays in this

manner. So, the statement

is perfectly valid. Either statement is equivalent to the statement

**Click here to view code image**

If you’re explicitly specifying the size of the array, make certain you leave enough space for the

terminating null character. So, in

the compiler has enough room in the array to place the terminating null character. However, in

the compiler can’t fit a terminating null character at the end of the array, and so it doesn’t put one

there (and it doesn’t complain about it either).

In general, wherever they appear in your program, character-string constants in the C language are

automatically terminated by the null character. This fact helps functions such as

determine when the end of a character string has been reached. So, in the call

**Click here to view code image**

the null character is automatically placed after the newline character in the character string, thereby

enabling the

 function to determine when it has reached the end of the format string.

The other feature to be mentioned here involves the display of character strings. The special format

characters

 inside a

 format string can be used to display an array of characters that is

terminated by the null character. So, if

 is a null-terminated array of characters, the

call

can be used to display the entire contents of the

 array at the terminal. The

 function

assumes when it encounters the

 format characters that the corresponding argument is a character

string that is terminated by a null character.

The two features just described were incorporated into the

 routine of Program 9.3, which

illustrates your revised

 function. Because you are no longer passing the number of

characters in each string as arguments to the function, the function must determine when the end of

each string is reached by testing for the null character. Also, when

 is copied into the

array, you want to be certain _not_ to also copy the null character because this ends the string in the

 array right there. You do need, however, to place a null character into the

 array

_after_

 has been copied so as to signal the end of the newly created string.

```
Program 9.3 Concatenating Character Strings
```

**Click here to view code image**

```
Program 9.3 Output
```

In the first

 loop of the

 function, the characters contained inside

 are copied

into the

 array until the null character is reached. Because the

 loop terminates as soon

as the null character is matched, it does not get copied into the

 array.

In the second loop, the characters from

 are copied into the

 array directly after the

final character from

. This loop makes use of the fact that when the previous

 loop finished

execution, the value of  was equal to the number of characters in

, excluding the null character.

Therefore, the assignment statement

is used to copy the characters from

 into the proper locations of

.

After the second loop is completed, the

 function puts a null character at the end of the

string. Study the function to ensure that you understand the use of  and . Many program errors when

dealing with character strings involve the use of an index number that is off by 1 in either direction.

Remember, to reference the first character of an array, an index number of 0 is used. In addition, if a

character array

 contains  characters, excluding the null byte, then

```
−
```

references the last (nonnull) character in the string, whereas

 references the null

character. Furthermore,

 must be defined to contain at least

 characters, bearing in

mind that the null character occupies a location in the array.

Returning to the program, the

 routine defines two

 arrays,

 and

, and sets their

values using the new initialization technique previously described. The array

 is defined to contain

20 characters, thus ensuring that sufficient space is reserved for the concatenated character string and

saving you from the trouble of having to precisely calculate its size.

The

 function is then called with the three strings

,

, and

 as arguments. The result,

as contained in

 after the

 function returns, is displayed using the

 format characters.

Although

 is defined to contain 20 characters, the

 function only displays characters

from the array up to the null character.

**Testing Two Character Strings for Equality**

You cannot directly test two strings to see if they are equal with a statement such as

because the equality operator can only be applied to simple variable types, such as

s,

s,

or

s, and not to more sophisticated types, such as structures or arrays.

To determine if two strings are equal, you must explicitly compare the two character strings character

by character. If you reach the end of both character strings at the same time, and if all of the characters

up to that point are identical, the two strings are equal; otherwise, they are not.

It might be a good idea to develop a function that can be used to compare two character strings, as

shown in Program 9.4. You can call the function

 and have it take as arguments

the two character strings to be compared. Because you are only interested in determining whether the

two character strings are equal, you can have the function return a

 value of

 (or nonzero)

if the two strings are identical, and

 (or zero) if they are not. In this way, the function can be

used directly inside test statements, such as in

**Click here to view code image**

```
Program 9.4 Testing Strings for Equality
```

**Click here to view code image**

```
Program 9.4 Output
```

The

 function uses a

 loop to sequence through the character strings

and

. The loop is executed so long as the two character strings are equal (

)

and so long as the end of either string is not reached (

).

The variable , which is used as the index number for both arrays, is incremented each time through

the

 loop.

The

 statement that executes after the

 loop has terminated determines if you have

simultaneously reached the end of both strings

 and

. You could have used the statement

instead to achieve the same results. If you _are_ at the end of both strings, the strings must be identical,

in which case

 is set to

 and returned to the calling routine. Otherwise, the strings

are not identical and

 is set to

 and returned.

In

, two character arrays

 and

 are set up and assigned the indicated initial

values. The first call to the

 function passes these two character arrays as

arguments. Because these two strings are not equal, the function correctly returns a value of

or .

The second call to the

 function passes the string

 twice. The function

correctly returns a

 value to indicate that the two strings are equal, as verified by the program’s

output.

The third call to the

 function is a bit more interesting. As you can see from this

example, you can pass a constant character string to a function that is expecting an array of characters

as an argument. In Chapter 10, “Pointers,” you see how this works. The

 function

compares the character string contained in

 to the character string

 and returns

 to indicate that the two strings are equal.

**Inputting Character Strings**

By now, you are used to the idea of displaying a character string using the

 format characters. But

what about reading in a character string from your window (or your “terminal window”)? Well, on

your system, there are several library functions that you can use to input character strings. The

 function can be used with the

 format characters to read in a string of characters up to a

blank space, tab character, or the end of the line, whichever occurs first. So, the statements

have the effect of reading in a character string typed into your terminal window and storing it inside

the character array

. Note that unlike previous

 calls, in the case of reading

strings, the  is _not_ placed before the array name (the reason for this is also explained in Chapter 10).

If the preceding

 call is executed, and the following characters are entered:

the string

 is read in by the

 function and is stored inside the

 array.

If the following line of text is typed instead:

just the string

 is stored inside the

 array because the blank space after the word

 terminates the string. If the

 call is executed again, this time the string

 is stored inside the

 array because the

 function always continues

scanning from the most recent character that was read in.

The

 function automatically terminates the string that is read in with a null character. So,

execution of the preceding

 call with the line of text

**Click here to view code image**

causes the entire lowercase alphabet to be stored in the first 26 locations of the

 array, with

 automatically set to the null character.

If

,

, and

 are defined to be character arrays of appropriate sizes, execution of the statement

**Click here to view code image**

with the line of text

results in the assignment of the string

 to

,

 to

, and

 to

. If the following line of text is typed instead:

it results in the assignment of the string

 to

, and

 to

. Because no

further characters appear on the line, the

 function then waits for more input to be entered.

In Program 9.5,

 is used to read three character strings.

```
Program 9.5 Reading Strings with
```

**Click here to view code image**

```
Program 9.5 Output
smart phone
apps
```

In the preceding program, the

 function is called to read in three character strings:

,

,

and

. Because the first line of text contains only two character strings—where the definition of a

character string to

 is a sequence of characters up to a space, tab, or the end of the line—

the program waits for more text to be entered. After this is done, the

 call is used to verify

that the strings

,

, and

 are correctly stored inside the string arrays

,

, and

, respectively.

If you type in more than 80 consecutive characters to the preceding program without pressing the

spacebar, the tab key, or the Enter (or Return) key,

 overflows one of the character arrays.

This might cause the program to terminate abnormally or cause unpredictable things to happen.

Unfortunately,

 has no way of knowing how large your character arrays are. When handed a

 format, it simply continues to read and store characters until one of the noted terminator characters

is reached.

If you place a number after the  in the

 format string, this tells

 the maximum number

of characters to read. So, if you used the following

 call:

**Click here to view code image**

instead of the one shown in Program 9.5,

 knows that no more than 80 characters are to be

read and stored into either

,

, or

. (You still have to leave room for the terminating null

character that

 stores at the end of the array. That’s why

 is used instead of

.)

**Single-Character Input**

The standard library provides several functions for the express purposes of reading and writing

single characters and entire character strings. A function called

 can be used to read in a

single character from the terminal. Repeated calls to the

 function return successive

single characters from the input. When the end of the line is reached, the function returns the newline

character

. So, if the characters “abc” are typed, followed immediately by the Enter (or Return)

key, the first call to the

 function returns the character

, the second call returns the

character

, the third call returns

, and the fourth call returns the newline character

. A

fifth call to this function causes the program to wait for more input to be entered from the terminal.

You might be wondering why you need the

 function when you already know how to

read in a single character with the

 format characters of the

 function. Using the

 function for this purpose is a perfectly valid approach; however, the

function is a more direct approach because its sole purpose is for reading in single characters, and,

therefore, it does not require any arguments. The function returns a single character that might be

assigned to a variable or used as desired by the program.

In many text-processing applications, you need to read in an entire line of text. This line of text is

frequently stored in a single place—generally called a “buffer”—where it is processed further. Using

the

 call with the

 format characters does not work in such a case because the string is

terminated as soon as a space is encountered in the input.

Also available from the function library is a function called

. The sole purpose of this

function—you guessed it—is to read in a single line of text. As an interesting program exercise,

Program 9.6 shows how a function similar to the

 function—called

 here—

can be developed using the

 function. The function takes a single argument: a character

array in which the line of text is to be stored. Characters read from the terminal window up to, but not

including, the newline character are stored in this array by the function.

```
Program 9.6 Reading Lines of Data
```

**Click here to view code image**

```
Program 9.6 Output
```

**Click here to view code image**

```
This is a sample line of text.
abcdefghijklmnopqrstuvwxyz
runtime library routines
```

The

 loop in the

 function is used to build up the input line inside the character array

. Each character that is returned by the

 function is stored in the next location of

the array. When the newline character is reached—signaling the end of the line—the loop is exited.

The null character is then stored inside the array to terminate the character string, replacing the

newline character that was stored there the last time that the loop was executed. The index number

```
−
```

 indexes the correct position in the array because the index number was incremented one extra

time inside the loop the last time it was executed.

The

 routine defines a character array called

 with enough space reserved to hold 81

characters. This ensures that an entire line (80 characters has historically been used as the line length

of a “standard terminal”) plus the null character can be stored inside the array. However, even in

windows that display 80 or fewer characters per line, you are still in danger of overflowing the array

if you continue typing past the end of the line without pressing the Enter (or Return) key. It is a good

idea to extend the

 function to accept as a second argument the size of the buffer. In this

way, the function can ensure that the capacity of the buffer is not exceeded.

Another good idea for this program is to improve the user interactivity by adding a prompt line that

informs the user what the program is looking for. Adding the following line before the

loop in the

 function makes things more clear for the program’s user:

**Click here to view code image**

A line like this can also specify the format you are looking for in a data point, like a dollar sign ($)

before a money amount, or a colon (:) between the hours and minutes of a time entry. Cues like this

are another way to minimize data-entry errors.

The program then enters a

 loop, which simply calls the

 function three times.

Each time that this function is called, a new line of text is read from the terminal. This line is simply

echoed back at the terminal to verify proper operation of the function. After the third line of text has

been displayed, execution of Program 9.6 is complete.

For your next program example (see Program 9.7), consider a practical text-processing application:

counting the number of words in a portion of text. This program develops a function called

, which takes as its argument a character string and which returns the number of

words contained in that string. For the sake of simplicity, assume here that a word is defined as a

sequence of one or more alphabetic characters. The function can scan the character string for the

occurrence of the first alphabetic character and considers all subsequent characters up to the first

nonalphabetic character as part of the same word. Then, the function can continue scanning the string

for the next alphabetic character, which identifies the start of a new word.

```
Program 9.7 Counting Words
```

**Click here to view code image**

```
Program 9.7 Output
```

**Click here to view code image**

The

 function is straightforward enough—it simply tests the value of the character

passed to it to determine if it is either a lowercase or uppercase letter. If it is either, the function

returns

, indicating that the character is alphabetic; otherwise, the function returns

.

The

 function is not as straightforward. The integer variable  is used as an index

number to sequence through each character in the string. The integer variable

 is

used as a flag to indicate whether you are currently in the process of looking for the start of a new

word. At the beginning of the execution of the function, you obviously _are_ looking for the start of a

new word, so this flag is set to

. The local variable

 is used for the obvious

purpose of counting the number of words in the character string.

For each character inside the character string, a call to the

 function is made to

determine whether the character is alphabetic. If the character is alphabetic, the

flag is tested to determine if you are in the process of looking for a new word. If you are, the value of

 is incremented by 1, and the

 flag is set to

, indicating that

you are no longer looking for the start of a new word.

If the character is alphabetic and the

 flag is

, this means that you are

currently scanning _inside_ a word. In such a case, the

 loop is continued with the next character in

the string.

If the character is not alphabetic—meaning either that you have reached the end of a word or that you

have still not found the beginning of the next word—the flag

 is set to

(even though it might already be

).

When all of the characters inside the character string have been examined, the function returns the

value of

 to indicate the number of words that were found in the character string.

It is helpful to present a table of the values of the various variables in the

 function to

see how the algorithm works. Table 9.1 shows such a table, with the first call to the

function from the preceding program as an example. The first line of Table 9.1 shows the initial value

of the variables

 and

 before the

 loop is entered. Subsequent

lines depict the values of the indicated variables each time through the

 loop. So, the second line

of the table shows that the value of

 has been set to  and the

 flag

set to

 () after the first time through the loop (after the

 has been processed). The last

line of the table shows the final values of the variables when the end of the string is reached. You

should spend some time studying this table, verifying the values of the indicated variables against the

logic of the

 function. After this has been accomplished, you should then feel

comfortable with the algorithm that is used by the function to count the number of words in a string.

**Table 9.1**** Execution of the**

**Function**

**The Null String**

Now consider a slightly more practical example of the use of the

 function. This

time, you make use of your

 function to allow the user to type in multiple lines of text.

The program then counts the total number of words in the text and displays the result.

To make the program more flexible, you do not limit or specify the number of lines of text that are

entered. Therefore, you must have a way for the user to “tell” the program when he is done entering

text. One way to do this is to have the user simply press the Enter (or Return) key an extra time after

the last line of text has been entered. When the

 function is called to read in such a

line, the function immediately encounters the newline character and, as a result, stores the null

character as the first (and only) character in the buffer. Your program can check for this special case

and can know that the last line of text has been entered after a line containing no characters has been

read.

A character string that contains no characters other than the null character has a special name in the C

language; it is called the _null string_. When you think about it, the use of the null string is still perfectly

consistent with all of the functions that you have defined so far in this chapter. The

 function correctly returns 0 as the size of the null string; your

function also properly concatenates “nothing” onto the end of another string; even your

 function works correctly if either or both strings are null (and in the latter case,

the function correctly calls these strings equal).

Always remember that the null string does, in fact, have a character in it, albeit a null one.

Sometimes, it becomes desirable to set the value of a character string to the null string. In C, the null

string is denoted by an adjacent pair of double quotation marks. So, the statement

defines a character array called

 and sets its value to the null string. Note that the character

string

 is _not_ the same as the character string

 because the second string contains a single blank

character. (If you are doubtful, send both strings to the

 function and see what

result comes back.)

Program 9.8 uses the

,

, and

 functions from

previous programs..

```
Program 9.8 Counting Words in a Piece of Text
```

**Click here to view code image**

```
Program 9.8 Output
```

**Click here to view code image**

```
Wendy glanced up at the ceiling where the mound of lasagna loomed
like a mottled mountain range. Within seconds, she was crowned with
ricotta ringlets and a tomato sauce tiara. Bits of beef formed meaty
moles on her forehead. After the second thud, her culinary coronation
was complete.
Return
```

The line labeled _Return_ indicates the pressing of the Enter or Return key.

The

 variable is used as a flag to indicate when the end of the input text has been

reached. The

 loop is executed as long as this flag is

. Inside this loop, the program

calls the

 function to read a line of text. The

 statement then tests the input line that

is stored inside the

 array to see if just the Enter (or Return) key was pressed. If so, then the

buffer contains the null string, in which case the

 flag is set to

 to signal that all of

the text has been entered.

If the buffer does contain some text, the

 function is called to count the number of

words in the

 array. The value that is returned by this function is added into the value of

, which contains the cumulative number of words from all lines of text entered thus far.

After the

 loop is exited, the program displays the value of

, along with some

informative text.

It might seem that the preceding program does not help to reduce your work efforts much because you

still have to manually enter all of the text at the terminal. But as you will see in Chapter 15, “Input and

Output Operations in C,” this same program can also be used to count the number of words contained

in a file stored on a disk, for example. So, an author using a computer system for the preparation of a

manuscript might find this program extremely valuable as it can be used to quickly determine the

number of words contained in the manuscript (assuming the file is stored as a normal text file and not

in some word processor format like Microsoft Word).

**Escape Characters**

As alluded to previously, the backslash character has a special significance that extends beyond its

use in forming the newline and null characters. Just as the backslash and the letter n, when used in

combination, cause subsequent printing to begin on a new line, so can other characters be combined

with the backslash character to perform special functions. These various backslash characters, often

referred to as _escape characters_, are summarized in Table 9.2.

**Table 9.2**** Escape Characters**

The first seven characters listed in Table 9.2 perform the indicated function on most output devices

when they are displayed. The _audible alert_ character,

, sounds a “bell.” So, the

 call

**Click here to view code image**

sounds an alert and displays the indicated message.

Including the backspace character

 inside a character string causes the terminal to backspace

one character at the point at which the character appears in the string, provided that it is supported.

Similarly, the function call

**Click here to view code image**

displays the value of , space over to the next tab setting (typically set to every eight columns by

default), displays the value of , space over to the next tab setting, and then displays the value of .

The horizontal tab character is particularly useful for lining up data in columns.

To include the backslash character itself inside a character string, two backslash characters are

necessary, so the

 call

**Click here to view code image**

displays the following:

**Click here to view code image**

Note that because the

 is encountered first in the string, a tab is not displayed in this case.

To include a double quotation character inside a character string, it must be preceded by a backslash.

So, the

 call

**Click here to view code image**

results in the display of the message

To assign a single quotation character to a character variable, the backslash character must be placed

before the quotation mark. If  is declared to be a variable of type

, the statement

assigns a single quotation character to .

The backslash character, followed immediately by a , is used to represent a  character. This is

sometimes necessary when dealing with _trigraphs_ in non-ASCII character sets. For more details,

consult Appendix A, “C Language Summary.”

The final four entries in Table 9.2 enable _any_ character to be included in a character string. In the

escape character

`nnn'`, `nnn` is a one- to three-digit _octal_ number. In the escape character

`nn'`, `nn` is a hexadecimal number. These numbers represent the internal _code_ of the character.

This enables characters that might not be directly available from the keyboard to be coded into a

character string. For example, to include an ASCII escape character, which has the value octal 33,

you could include the sequence

 or

 inside your string.

The null character

 is a special case of the escape character sequence described in the

preceding paragraph. It represents the character that has a value of . In fact, because the value of the

null character _is_ , this knowledge is frequently used by programmers in tests and loops dealing with

variable-length character strings. For example, the loop to count the length of a character string in the

function

 from Program 9.2 can also be equivalently coded as follows:

The value of

 is nonzero until the null character is reached, at which point the

 loop is exited.

It should once again be pointed out that these escape characters are only considered a single character

inside a string. So, the character string

 actually consists of nine characters

(not counting the terminating null): the character

, the double quotation character

, the

five characters in the word

, the double quotation character once again, and the newline

character. Try passing the preceding character string to the

 function to verify

that nine is indeed the number of characters in the string (again, excluding the terminating null).

A _universal character name_ is formed by the characters u followed by four hexadecimal numbers

or the characters U followed by eight hexadecimal numbers. It is used for specifying characters from

extended character sets; that is, character sets that require more than the standard eight bits for

internal representation. The universal character name escape sequence can be used to form identifier

names from extended character sets, as well as to specify 16-bit and 32-bit characters inside wide

character string and character string constants. For more information, refer to Appendix A.

**More on Constant Strings**

If you place a backslash character at the very end of the line and follow it immediately by a carriage

return, it tells the C compiler to ignore the end of the line. This line continuation technique is used

primarily for continuing long constant character strings onto the next line and, as you see in Chapter

12, “The Preprocessor,” for continuing a _macro_ definition onto the next line.

Without the line continuation character, your C compiler generates an error message if you attempt to

initialize a character string across multiple lines; for example:

**Click here to view code image**

By placing a backslash character at the end of each line to be continued, a character string constant

can be written over multiple lines:

**Click here to view code image**

It is necessary to begin the continuation of the character string constant at the _beginning_ of the next

line because, otherwise, the leading blank spaces on the line get stored in the character string. The

preceding statement, therefore, has the net result of defining the character array

 and of

initializing its elements to the character string

**Click here to view code image**

Another way to break up long character strings is to divide them into two or more adjacent strings.

Adjacent strings are constant strings separated by zero or more spaces, tabs, or newlines. The

compiler automatically concatenates adjacent strings together. Therefore, writing the strings

is syntactically equivalent to writing the single string

So, the

 array can also be set to the letters of the alphabet by writing

**Click here to view code image**

Finally, the three

 calls

**Click here to view code image**

all pass a _single_ argument to

 because the compiler concatenates the strings together in

the second and third calls.

**Character Strings, Structures, and Arrays**

You can combine the basic elements of the C programming language to form very powerful

programming constructs in many ways. In Chapter 8, “Working with Structures,” for example, you

saw how you could easily define an array of structures. Program 9.9 further illustrates the notion of

arrays of structures, combined with the variable-length character string.

Suppose you want to write a computer program that acts like a dictionary. If you had such a program,

you could use it whenever you came across a word whose meaning was not clear. You could type the

word into the program, and the program could then automatically “look up” the word inside the

dictionary and tell you its definition.

If you contemplate developing such a program, one of the first thoughts that comes to mind is the

representation of the word and its definition inside the computer. Obviously, because the word and its

definition are logically related, the notion of a structure comes immediately to mind. You can define a

structure called

, for example, to hold the word and its definition:

In the preceding structure definition, you have defined enough space for a 14-letter word (remember,

you are dealing with variable-length character strings, so you need to leave room for the null

character) plus a 49-character definition. The following is an example of a variable defined to be of

type

 that is initialized to contain the word “blob” and its definition.

**Click here to view code image**

Because you want to provide for many words inside your dictionary, it seems logical to define an

array of

 structures, such as in

**Click here to view code image**

which allows for a dictionary of 100 words. Obviously, this is far from sufficient if you are interested

in setting up an English language dictionary, which requires at least 100,000 entries to be of any

value. In that case, you would probably adopt a more sophisticated approach, one that would

typically involve storing the dictionary on the computer’s disk, as opposed to storing its entire

contents in memory.

Having defined the structure of your dictionary, you should now think a bit about its organization.

Most dictionaries are organized alphabetically. It makes sense to organize yours the same way. For

now, assume that this is because it makes the dictionary easier to read. Later, you see the real

motivation for such an organization.

Now, it’s time to think about the development of the program. It is convenient to define a function to

look up a word inside the dictionary. If the word is found, the function could return the entry number

of the word inside the dictionary; otherwise, the function could return −1 to indicate that the word

was not found in the dictionary. So, a typical call to this function, which you can call

,

might appear as follows:

**Click here to view code image**

In this case, the

 function searches

 for the word as contained in the

character string

. The third argument,

, represents the number of entries in the

dictionary. The function searches the dictionary for the specified word and returns the entry number in

the dictionary if the word is found, or returns −1 if the word is not found.

In Program 9.9, the

 function uses the

 function defined in Program

9.4 to determine if the specified word matches an entry in the dictionary.

```
Program 9.9 Using the Dictionary Lookup Program
```

**Click here to view code image**

```
Program 9.9 Output
```

**Click here to view code image**

```
agar
Program 9.9 Output (Rerun)
```

**Click here to view code image**

```
accede
```

The

 function sequences through each entry in the dictionary. For each such entry, the

function calls the

 function to determine if the character string

 matches

the

 member of the particular dictionary entry. If it does match, the function returns the value of

the variable , which is the entry number of the word that was found in the dictionary. The function is

exited immediately upon execution of the

 statement, despite the fact that the function is in the

middle of executing a

 loop.

If the

 function exhausts all the entries in the dictionary without finding a match, the

 statement after the

 loop is executed to return the “not found” indication (−1) back to the

caller.

**A Better Search Method**

The method used by the

 function to search for a particular word in the dictionary is

straightforward enough; the function simply performs a sequential search through all the entries in the

dictionary until either a match is made or the end of the dictionary is reached. For a small-sized

dictionary like the one in your program, this approach is perfectly fine. However, if you start dealing

with large dictionaries containing hundreds or perhaps even thousands of entries, this approach might

no longer be sufficient because of the time it takes to sequentially search through all of the entries.

The time required can be considerable—even though considerable in this case could mean only a

fraction of a second. One of the prime considerations that must be given to any sort of information

retrieval program is that of speed. Because the searching process is one that is so frequently used in

computer applications, much attention has been given by computer scientists to developing efficient

algorithms for searching (about as much attention as has been given to the process of sorting).

You can make use of the fact that your dictionary is in alphabetical order to develop a more efficient

 function. The first obvious optimization that comes to mind is in the case that the word

you are looking for does not exist in the dictionary. You can make your

 function

“intelligent” enough to recognize when it has gone too far in its search. For example, if you look up

the word “active” in the dictionary defined in Program 9.9, as soon as you reach the word “acumen,”

you can conclude that “active” is not there because, if it was, it would have appeared in the

dictionary _before_ the word “acumen.”

As was mentioned, the preceding optimization strategy does help to reduce your search time

somewhat, but only when a particular word is _not_ present in the dictionary. What you are really

looking for is an algorithm that reduces the search time in most cases, not just in one particular case.

Such an algorithm exists under the name of the _binary search_.

The strategy behind the binary search is relatively simple to understand. To illustrate how this

algorithm works, take an analogous situation of a simple guessing game. Suppose I pick a number

from 1 to 99 and then tell you to try to guess the number in the fewest number of guesses. For each

guess that you make, I can tell you if you are too low, too high, or if your guess is correct. After a few

tries at the game, you will probably realize that a good way to narrow in on the answer is by using a

halving process. For example, if you take 50 as your first guess, an answer of either “too high” or

“too low” narrows the possibilities down from 100 to 49. If the answer was “too high,” the number

must be from 1 to 49, inclusive; if the answer was “too low,” the number must be from 51 to 99,

inclusive.

You can now repeat the halving process with the remaining 49 numbers. So if the first answer was

“too low,” the next guess should be halfway between 51 and 99, which is 75. This process can be

continued until you finally narrow in on the answer. On the average, this procedure takes far less time

to arrive at the answer than any other search method.

The preceding discussion describes precisely how the binary search algorithm works. The following

provides a formal description of the algorithm. In this algorithm, you are looking for an element _x_

inside an array _M_, which contains _n_ elements. The algorithm assumes that the array _M_ is sorted in

ascending order.

**Binary Search Algorithm**

**Step 1:** Set _low_ to 0, _high_ to _n_ − 1.

**Step 2:** If _low_ > _high_, _x_ does not exist in _M_ and the algorithm terminates.

**Step 3:** Set _mid_ to (_low_ + _high_) / 2.

**Step 4:** If M[_mid_] < _x_, set _low_ to _mid_ + 1 and go to step 2.

**Step 5:** If M[_mid_] > _x_, set _high_ to _mid_ − 1 and go to step 2.

**Step 6:** M[_mid_] equals _x_ and the algorithm terminates.

The division performed in step 3 is an integer division, so if _low_ is 0 and _high_ is 49, the value of _mid_

is 24.

Now that you have the algorithm for performing a binary search, you can rewrite your

function to use this new search strategy. Because the binary search must be able to determine if one

value is less than, greater than, or equal to another value, you might want to replace your

 function with another function that makes this type of determination for two

character strings. Call the function

 and have it return the value `−` if the first

string is lexicographically less than the second string,  if the two strings are equal, and  if the first

string is lexicographically greater than the second string. So, the function call

**Click here to view code image**

returns the value `−` because the first string is lexicographically less than the second string (think of

this to mean that the first string occurs _before_ the second string in a dictionary). And, the function call

**Click here to view code image**

returns the value  because “zioty” is lexicographically greater than “yucca.”

In Program 9.10, the new

 function is presented. The

 function now

uses the binary search method to scan through the dictionary. The

 routine remains unchanged

from the previous program.

```
Program 9.10 Modifying the Dictionary Lookup Using Binary Search
```

**Click here to view code image**

```
Program 9.10 Output
```

**Click here to view code image**

```
aigrette
```

```
Program 9.10 Output (Rerun)
```

**Click here to view code image**

```
acerb
```

The

 function is identical to the

 function up through the

end of the

 loop. When the

 loop is exited, the function analyzes the two characters that

resulted in the termination of the

 loop. If

 is less than

,

 must be

lexicographically less than

. In such a case, −1 is returned. If

 is equal to

, the two

strings are equal so 0 is returned. If neither is true,

 must be lexicographically greater than

, in

which case 1 is returned.

The

 function defines

 variables

 and

 and assigns them initial values

defined by the binary search algorithm. The

 loop executes as long as

 does not exceed

. Inside the loop, the value

 is calculated by adding

 and

 and dividing the result

by 2. The

 function is then called with the word contained in

 and the word you are searching for as arguments. The returned value is

assigned to the variable

.

If

 returns a value of −1—indicating that

 is

less than

—

 sets the value of

 to

 + 1. If

returns 1—indicating that

 is greater than

—

sets the value of

 to

 − 1. If neither −1 nor 1 is returned, the two strings must be equal, and,

in that case,

 returns the value of

, which is the entry number of the word in the

dictionary.

If

 eventually exceeds

, the word is not in the dictionary. In that case,

 returns

−1 to indicate this “not found” condition.

**Character Operations**

Character variables and constants are frequently used in relational and arithmetic expressions. To

properly use characters in such situations, it is necessary for you to understand how they are handled

by the C compiler.

Whenever a character constant or variable is used in an expression in C, it is automatically converted

to, and subsequently treated as, an integer value.

In Chapter 5, “Making Decisions,” you saw how the expression

could be used to determine if the character variable  contained a lowercase letter. As mentioned

there, such an expression could be used on systems that used an ASCII character representation

because the lowercase letters are represented sequentially in ASCII, with no other characters in-

between. The first part of the preceding expression, which compares the value of  against the value

of the character constant

, is actually comparing the value of  against the internal representation

of the character

. In ASCII, the character

 has the value

, the character

 has the value

, and so on. Therefore, the expression

 is TRUE (nonzero) for any lowercase character

contained in  because it has a value that is greater than or equal to 97. However, because there are

characters other than the lowercase letters whose ASCII values are greater than 97 (such as the open

and close braces), the test must be bounded on the other end to ensure that the result of the expression

is TRUE for lowercase characters only. For this reason,  is compared against the character

,

which, in ASCII, has the value

.

Because comparing the value of  against the characters

 and

 in the preceding expression

actually compares  to the numerical representations of

 and

, the expression

could be equivalently used to determine if  is a lowercase letter. The first expression is preferred,

however, because it does not require the knowledge of the specific numerical values of the characters

 and

, and because its intentions are less obscure.

The

 call

can be used to print out the value that is used to internally represent the character stored inside . If

your system uses ASCII, the statement

displays 97, for example.

Try to predict what the following two statements would produce:

Because the value of

 is

 in ASCII, the effect of the first statement is to assign the value

 to

the character variable . Because this value represents the character

 in ASCII, this is the

character that is displayed by the

 call.

Although adding one to a character constant hardly seems practical, the preceding example gives way

to an important technique that is used to convert the characters

 through

 into their

corresponding numerical values  through . Recall that the character

 is not the same as the

integer 0, the character

 is not the same as the integer 1, and so on. In fact, the character

 has

the numerical value

 in ASCII, which is what is displayed by the following

 call:

Suppose the character variable  contains one of the characters

 through ’

 and that you want to

convert this value into the corresponding integer 0 through 9. Because the digits of virtually all

character sets are represented by sequential integer values, you can easily convert  into its integer

equivalent by subtracting the character constant

 from it. Therefore, if  is defined as an integer

variable, the statement

has the effect of converting the character digit contained in  into its equivalent integer value.

Suppose  contained the character

, which, in ASCII, is the number 53. The ASCII value of

is 48, so execution of the preceding statement results in the integer subtraction of 48 from 53, which

results in the integer value  being assigned to . On a machine that uses a character set other than

ASCII, the same result would most likely be obtained, even though the internal representations of

 and

 might differ.

The preceding technique can be extended to convert a character string consisting of digits into its

equivalent numerical representation. This has been done in Program 9.11 in which a function called

 is presented to convert the character string passed as its argument into an integer

value. The function ends its scan of the character string after a non-digit character is encountered and

returns the result back to the calling routine. It is assumed that an

 variable is large enough to

hold the value of the converted number.

```
Program 9.11 Converting a String to its Integer Equivalent
```

**Click here to view code image**

```
Program 9.11 Output
```

The

 loop is executed as long as the character contained in

 is a digit character.

Each time through the loop, the character contained in

 is converted into its equivalent

integer value and is then added into the value of

 multiplied by 10. To see how this technique

works, consider execution of this loop when the function is called with the character string

 as

an argument: The first time through the loop,

 is assigned the value of

```
−
```

. Because

 contains the character

, this results in the value  being assigned to

. Because the value of

 is  the first time through the loop, multiplying it by 10

produces 0, which is added to

 and stored back in

. So, by the end of the first

pass through the loop,

 contains the value .

The second time through the loop,

 is set equal to 4, as calculated by subtracting

from

. Multiplying

 by 10 produces 20, which is added to the value of

,

producing

 as the value stored in

.

The third time through the loop,

 is equal to

```
−
```

, or 5, which is added into the

value of

 multiplied by 10 (240). Thus, the value

 is the value of

 after the loop

has been executed for the third time.

Upon encountering the terminating null character, the

 loop is exited and the value of

,

, is returned to the calling routine.

The

 function could be improved in two ways. First, it doesn’t handle negative

numbers. Second, it doesn’t let you know whether the string contained _any_ valid digit characters at

all. For example,

 returns 0. These improvements are left as an exercise.

This discussion concludes this chapter on character strings. As you can see, C provides capabilities

that enable character strings to be efficiently and easily manipulated. The library actually contains a

wide variety of library functions for performing operations on strings. For example, it offers the

function

 to calculate the length of a character string;

 to compare two strings;

 to concatenate two strings;

 to copy one string to another;

 to

convert a string to an integer; and

,

,

, and

 to

test whether a character is uppercase, lowercase, alphabetic, or a digit. A good exercise is to rewrite

the examples from this chapter to make use of these routines. Consult Appendix B, “The Standard C

Library,” which lists many of the functions available from the library.

**Exercises**

**1.** Type in and run the 11 programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** Why could you have replaced the

 statement of the

 function of

Program 9.4 with the statement

**Click here to view code image**

to achieve the same results?

**3.** The

 function from Programs 9.7 and 9.8 incorrectly counts a word that

contains an apostrophe as two separate words. Modify this function to correctly handle this

situation. Also, extend the function to count a sequence of positive or negative numbers,

including any embedded commas and periods, as a single word.

**4.** Write a function called

 to extract a portion of a character string. The function

should be called as follows:

**Click here to view code image**

where

 is the character string from which you are extracting the substring,

 is an

index number into

 indicating the first character of the

,

 is the

number of characters to be extracted from the

 string, and

 is an array of

characters that is to contain the extracted substring. For example, the call

**Click here to view code image**

extracts the substring

 (three characters starting with character number 4) from the string

 and places the result in

.

Be certain the function inserts a null character at the end of the substring in the result array.

Also, have the function check that the requested number of characters does, in fact, exist in the

string. If this is not the case, have the function end the substring when it reaches the end of the

source string. So, for example, a call such as

**Click here to view code image**

should just place the string “words” inside the result array, even though 20 characters were

requested by the call.

**5.** Write a function called

 to determine if one character string exists inside

another string. The first argument to the function should be the character string that is to be

searched and the second argument is the string you are interested in finding. If the function finds

the specified string, have it return the location in the source string where the string was found. If

the function does not find the string, have it return −1. So, for example, the call

**Click here to view code image**

searches the string

 for the string

. Because

 does exist

inside the source string, the function returns 3 to indicate the starting position inside the source

string where

 was found.

**6.** Write a function called

 to remove a specified number of characters from

a character string. The function should take three arguments: the source string, the starting index

number in the source string, and the number of characters to remove. So, if the character array

 contains the string

 the call

has the effect of removing the characters “wrong” (the word “wrong” plus the space that

follows) from the array

. The resulting string inside

 is then

.

**7.** Write a function called

 to insert one character string into another string.

The arguments to the function should consist of the source string, the string to be inserted, and

the position in the source string where the string is to be inserted. So, the call

**Click here to view code image**

with

 as originally defined in the previous exercise, results in the character string

being inserted inside

, beginning at

. Therefore, the character string

 is stored inside the

 array after the function returned.

**8.** Using the

,

, and

 functions from

preceding exercises, write a function called

 that takes three character

string arguments as follows

**Click here to view code image**

and that replaces

 inside source with the character string

. The function should call the

 function to locate

 inside source, then call the

function to remove

 from source, and finally call the

 function to insert

 into source at the proper location.

So, the function call

**Click here to view code image**

replaces the first occurrence of the character string

 inside the character string

, if it

exists, with the string

. Similarly, the function call

**Click here to view code image**

has the effect of removing the first asterisk inside the

 array because the replacement

string is the null string.

**9.** You can extend even further the usefulness of the

 function from the

preceding exercise if you have it return a value that indicates whether the replacement

succeeded, which means that the string to be replaced was found inside the source string. So, if

the function returns

 if the replacement succeeds and

 if it does not, the loop

**Click here to view code image**

could be used to remove _all_ blank spaces from

, for example.

Incorporate this change into the

 function and try it with various character

strings to ensure that it works properly.

**10.** Write a function called

 that sorts a dictionary, as defined in Programs

9.9 and 9.10, into alphabetical order.

**11.** Extend the

 function from Program 9.11 so that if the first character of the string

is a minus sign, the value that follows is taken as a negative number.

**12.** Write a function called

 that converts a character string into a floating-point

value. Have the function accept an optional leading minus sign. So, the call

should return the value `−`

.

**13.** If  is a lowercase character, the expression

produces the uppercase equivalent of , assuming an ASCII character set.

Write a function called

 that converts all lowercase characters in a string into

their uppercase equivalents.

**14.** Write a function called

 that converts an integer value into a character string. Be

certain the function handles negative integers properly.

## 10. Pointers

In this chapter, you examine one of the most sophisticated features of the C programming language:

pointers. In fact, the power and flexibility that C provides in dealing with pointers serve to set it apart

from many other programming languages. Pointers enable you to effectively represent complex data

structures, to change values passed as arguments to functions, to work with memory that has been

allocated “dynamically” (see Chapter 16, “Miscellaneous and Advanced Features”), and to more

concisely and efficiently deal with arrays.

As you become a more proficient C programmer, you will find yourself using pointers in all aspects

of the development process, so this chapter covers a wide range of ways to implement and use

pointers including

 Defining simple pointers

 Using pointers in common C expressions

 Implementing pointers to structures, arrays, and functions

 Using pointers to create linked lists

 Applying the

 keyword to pointers

 Passing pointers as arguments to functions

Again, while this is some of the most challenging topics you will cover in your C programming

learning process, once you gain a fundamental understanding of these topics, your programs will gain

significant elegance and power.

**Pointers and Indirection**

To understand the way in which pointers operate, it is first necessary to understand the concept of

_indirection_. You are familiar with this concept from your everyday life. For example, suppose you

need to buy a new ink cartridge for your printer. In the company that you work for, all purchases are

handled by the Purchasing department. So, you call Jim in Purchasing and ask him to order the new

cartridge for you. Jim, in turn, calls the local supply store to order the cartridge. This approach to

obtain your new cartridge is actually an indirect one because you are not ordering the cartridge

directly from the supply store yourself.

This same notion of indirection applies to the way pointers work in C. A pointer provides an indirect

means of accessing the value of a particular data item. And just as there are reasons why it makes

sense to go through the Purchasing department to order new cartridges (you don’t have to know which

particular store the cartridges are being ordered from, for example), so are there good reasons why, at

times, it makes sense to use pointers in C.

**Defining a Pointer Variable**

But enough talk—it’s time to see how pointers actually work. Suppose you define a variable called

 as follows:

You can define another variable, called

, that can be used to enable you to indirectly

access the value of

 by the declaration

The asterisk defines to the C system that the variable

 is of type _pointer to_

. This

means that

 is used in the program to indirectly access the value of one or more

integer values.

You have seen how the  operator was used in the

 calls of previous programs. This unary

operator, known as the _address_ operator, is used to make a pointer to an object in C. So, if  is a

variable of a particular type, the expression

 is a pointer to that variable. The expression

 can

be assigned to any pointer variable, if desired, that has been declared to be a pointer to the same type

as .

Therefore, with the definitions of

 and

 as given, you can write a statement

such as

to set up the indirect reference between

 and

. The address operator has the

effect of assigning to the variable

, not the value of

, but a _pointer_ to the

variable

. The link that has been made between

 and

 is

conceptualized in Figure 10.1. The directed line illustrates the idea that

 does not

directly contain the value of

, but a pointer to the variable

.

Figure 10.1 Pointer to an integer.

To reference the contents of

 through the pointer variable

, you use the

_indirection_ operator, which is the asterisk . So, if  is defined as type

, the statement

assigns the value that is indirectly referenced through

 to the variable . Because

 was previously set pointing to

, this statement has the effect of assigning the

value contained in the variable

—which is

—to the variable .

The previous statements have been incorporated into Program 10.1, which illustrates the two

fundamental pointer operators: the address operator, , and the indirection operator, .

```
Program 10.1 Illustrating Pointers
```

**Click here to view code image**

```
Program 10.1 Output
```

The variables

 and  are declared to be integer variables in the normal fashion. On the next

line, the variable

 is declared to be of type “pointer to

.” Note that the two lines

of declarations could have been combined into the single line

**Click here to view code image**

Next, the address operator is applied to the variable

. This has the effect of creating a pointer

to this variable, which is then assigned by the program to the variable

.

Execution of the next statement in the program,

proceeds as follows: The indirection operator tells the C system to treat the variable

as containing a pointer to another data item. This pointer is then used to access the desired data item,

whose type is specified by the declaration of the pointer variable. Because you told the compiler that

 points to integers when you declared the variable, the compiler knows that the value

referenced by the expression

 is an integer. And because you set

 to

point to the integer variable

 in the previous program statement, it is the value of

 that

is indirectly accessed by this expression.

You should realize that Program 10.1 is a manufactured example of the use of pointers and does not

show a practical use for them in a program. Such motivation is presented shortly, after you have

become familiar with the basic ways in which pointers can be defined and manipulated in a program.

Program 10.2 illustrates some interesting properties of pointer variables. Here, a pointer to a

character is used.

```
Program 10.2 More Pointer Basics
```

**Click here to view code image**

```
Program 10.2 Output
```

The character variable  is defined and initialized to the character

. In the next line of the

program, the variable

 is defined to be of type “pointer to

,” meaning that

whatever value is stored inside this variable should be treated as an indirect reference (pointer) to a

character. Notice that you can assign an initial value to this variable in the normal fashion. The value

that you assign to

 in the program is a pointer to the variable , which is obtained

by applying the address operator to the variable . (Note that this initialization generates a compiler

error if  had been defined _after_ this statement because a variable must always be declared _before_ its

value can be referenced in an expression.)

The declaration of the variable

 and the assignment of its initial value could have

been equivalently expressed in two separate statements as

(and _not_ by the statements

as might be implied from the single-line declaration).

Always remember, that the value of a pointer in C is meaningless until it is set pointing to something.

The first

 call simply displays the contents of the variable  and the contents of the

variable that is referenced by

. Because you set

 to point to the

variable , the value that is displayed is the contents of , as verified by the first line of the

program’s output.

In the next line of the program, the character

 is assigned to the character variable . Because

 still points to the variable , displaying the value of

 in the

subsequent

 call correctly displays this new value of  at the terminal. This is an

important concept. Unless the value of

 is changed, the expression

_always_ accesses the value of . So, as the value of  changes, so does the value

of

.

The previous discussion can help you to understand how the program statement that appears next in

the program works. Unless

 is changed, the expression

 always

references the value of . Therefore, in the expression

you are assigning the left parenthesis character to . More formally, the character

 is assigned to

the variable that is pointed to by

. You know that this variable is  because you

placed a pointer to  in

 at the beginning of the program.

The preceding concepts are the key to your understanding of the operation of pointers. Please review

them at this point if they still seem a bit unclear.

**Using Pointers in Expressions**

In Program 10.3, two integer pointers,

 and

, are defined. Notice how the value referenced by a

pointer can be used in an arithmetic expression. If

 is defined to be of type “pointer to integer,”

what conclusion do you think can be made about the use of

 in an expression?

```
Program 10.3 Using Pointers in Expressions
```

**Click here to view code image**

```
Program 10.3 Output
```

**Click here to view code image**

After defining the integer variables

 and

 and the integer pointer variables

 and

, the

program then assigns the value  to

 and stores a pointer to

 inside

. Next, the value of

 is

calculated with the following expression:

As implied from the discussions of Program 10.2, if a pointer

 points to a variable , and

 has

been defined to be a pointer to the same data type as is , then use of

 in an expression is, in all

respects, identical to the use of  in the same expression.

Because in Program 10.3 the variable

 is defined to be an integer pointer, the preceding expression

is evaluated using the rules of integer arithmetic. And because the value of

 is  (

 points to

), the final result of the evaluation of the preceding expression is

, which is the value that is

assigned to

. (The pointer reference operator  has higher precedence than the arithmetic operation

of division. In fact, this operator, as well as the address operator , has higher precedence than _all_

binary operators in C.)

In the next statement, the value of the pointer

 is assigned to

. This assignment is perfectly valid

and has the effect of setting

 to point to the same data item to which

 points. Because

 points

to

, after the assignment statement has been executed,

_also_ points to

 (and you can have as

many pointers to the same item as you want in C).

The

 call verifies that the values of

,

, and

 are all the same () and that the

value of

 was set to

 by the program.

**Working with Pointers and Structures**

You have seen how a pointer can be defined to point to a basic data type, such as an

 or a

.

But pointers can also be defined to point to structures. In Chapter 8, “Working with Structures,” you

defined your

 structure as follows:

Just as you defined variables to be of type

, as in

so can you define a variable to be a pointer to a

 variable:

The variable

, as just defined, then can be used in the expected fashion. For example, you

can set it to point to

 with the assignment statement

After such an assignment has been made, you then can indirectly access any of the members of the

 structure pointed to by

 in the following way:

This statement has the effect of setting the day of the

 structure pointed to by

 to 21.

The parentheses are required because the structure member operator . has higher precedence than the

indirection operator .

To test the value of

 stored in the

 structure pointed to by

, a statement such as

**Click here to view code image**

can be used.

Pointers to structures are so often used in C that a special operator exists in the language. The

structure pointer operator

, which is the dash followed by the greater than sign, permits

expressions that would otherwise be written as

to be more clearly expressed as

So, the previous

 statement can be conveniently written as

Program 8.1, the first program that illustrated structures, was rewritten using the concept of structure

pointers, as shown in Program 10.4.

```
Program 10.4 Using Pointers to Structures
```

**Click here to view code image**

```
Program 10.4 Output
```

**Click here to view code image**

Figure 10.2 depicts how the variables

 and

 would look after all of the assignment

statements from the preceding program have been executed.

Figure 10.2 Pointer to a structure.

Once again, it should be pointed out that there is no real motivation shown here as to why you should

even bother using a structure pointer when it seems as though you can get along just fine without it (as

you did in Program 8.1). You will discover the motivation shortly.

**Structures Containing Pointers**

Naturally, a pointer also can be a member of a structure. In the structure definition

a structure called

 is defined to contain two integer pointers, the first one called

 and the

second one

. You can define a variable of type

 in the usual way:

The variable

 can now be used in the normal fashion, remembering that

 itself

is _not_ a pointer, but a structure variable that has two pointers as its members.

Program 10.5 shows how the

 structure can be handled in a C program.

```
Program 10.5 Using Structures Containing Pointers
```

**Click here to view code image**

```
Program 10.5 Output
```

**Click here to view code image**

After the variables have been defined, the assignment statement

sets the

 member of

 pointing to the integer variable

, whereas the next statement

sets the

 member pointing to

. Next, `−`

 is assigned to the variable that is pointed to by

. Because you just set this to point to

, `−`

 is stored in

. No parentheses are

needed in this assignment statement because, as mentioned previously, the structure member operator .

has higher precedence than the indirection operator. Therefore, the pointer is correctly referenced

from the structure _before_ the indirection operator is applied. Of course, parentheses could have been

used just to play it safe, as at times it can be difficult to try to remember which of two operators has

higher precedence.

The two

 calls that follow each other in the preceding program verify that the correct

assignments were made.

Figure 10.3 has been provided to help you understand the relationship between the variables

,

,

and

 after the assignment statements from Program 10.5 have been executed. As you can

see in Figure 10.3, the

 member points to the variable

, which contains the value

, whereas

the

 member points to the variable

, which contains the value `−`

.

Figure 10.3 Structure containing pointers.

**Linked Lists**

The concepts of pointers to structures and structures containing pointers are very powerful ones in C,

for they enable you to create sophisticated data structures, such as _linked lists_, _doubly linked lists_,

and _trees_.

Suppose you define a structure as follows:

**Click here to view code image**

This defines a structure called

, which contains two members. The first member of the

structure is a simple integer called

. The second member of the structure is a member called

, which is a _pointer to an_

_structure_. Think about this for a moment. Contained inside an

 structure is a pointer to another

 structure. This is a perfectly valid concept in the C

language. Now suppose you define two variables to be of type

 as follows:

You set the next pointer of structure

 to point to structure

 by executing the following statement:

This statement effectively makes a link between

 and

, as depicted in Figure 10.4.

Figure 10.4 Linked structures.

Assuming a variable

 were also defined to be of type

, you could add another

link with the following statement:

This resulting chain of linked entries, known more formally as a _linked list_, is illustrated in Figure

10.5. Program 10.6 illustrates this linked list.

Figure 10.5 A linked list.

```
Program 10.6 Using Linked Lists
```

**Click here to view code image**

```
Program 10.6 Output
```

The structures

,

, and

 are defined to be of type

, which consists of an

integer member called

 and a pointer to an

 structure called

. The program then

assigns the values

,

, and

 to the value members of

,

, and

, respectively.

The next two statements in the program

set up the linked list, with the

 member of

 pointing to

 and the

 member of

pointing to

.

Execution of the statement

proceeds as follows: The

 member of the

 structure pointed to by

 is

accessed and assigned to the integer variable . Because you set

 to point to

, the

 member of

 is accessed by this statement. Therefore, this statement has the net result of

assigning 200 to , as verified by the

 call that follows in the program. You might want to

verify that the expression

 is the correct one to use and not

,

because the

 field contains a pointer to a structure, and not the structure itself. This

distinction is important and can quickly lead to programming errors if it is not fully understood.

The structure member operator . and the structure pointer operator

 have the same precedence in

the C language. In expressions such as the preceding one, where both operators are used, the

operators are evaluated from left to right. Therefore, the expression is evaluated as

which is what was intended.

The second

 call in Program 10.6 displays the

 member that is pointed to by

. Because you set

 to point to

, the contents of

 are displayed by

the program.

As mentioned, the concept of a linked list is a very powerful one in programming. Linked lists greatly

simplify operations such as the insertion and removal of elements from large lists of sorted items.

For example,  if

,

, and

 are as defined previously, you can easily remove

 from the list

simply by setting the

 field of

 to point to whatever

 is pointing to:

This statement has the effect of copying the pointer contained in

 into

, and,

because

 was set to point to

,

 is now pointing to

. Furthermore, because

 no longer points to

, you have effectively removed it from your list. Figure 10.6 depicts this

situation after the preceding statement is executed. Of course, you could have set

 pointing to

directly with the statement

Figure 10.6 Removing an entry from a linked list.

but this latter statement is not as general because you must know in advance that

 is pointing to

.

Inserting an element into a list is just as straightforward. If you want to insert a

called

 after

 in the list, you can simply set

 to point to whatever

was pointing to, and then set

 to point to

. So, the sequence of statements

inserts

 into the list, immediately after entry

. Note that the sequence of the preceding

statements is important because executing the second statement first overwrites the pointer stored in

 before it has a chance to be assigned to

. The inserted element

 is

depicted in Figure 10.7. Notice that

 is not shown between

 and

. This is to emphasize that

 can be anywhere in memory and does not have to physically occur after

 and before

.

This is one of the main motivations for the use of a linked list approach for storing information:

Entries of the list do not have to be stored sequentially in memory, as is the case with elements in an

array.

Figure 10.7 Inserting an element into a linked list.

Before developing some functions to work with linked lists, two more issues must be discussed.

Usually associated with a linked list is at least one pointer to the list. Often, a pointer to the start of

the list is kept. So, for your original three-element list, which consisted of

,

, and

, you can

define a variable called

 and set it to point to the beginning of the list with the

statement

**Click here to view code image**

assuming that

 has been previously defined. A pointer to a list is useful for sequencing through the

entries in the list, as you see shortly.

The second issue to be discussed involves the idea of having some way to identify the end of the list.

This is needed so that a procedure that searches through the list, for example, can tell when it has

reached the final element in the list. By convention, a constant value of  is used for such a purpose

and is known as the _null_ pointer. You can use the null pointer to mark the end of a list by storing this

value in the pointer field of the last entry of the list.1

1. _A null pointer is not necessarily internally represented as the value_`0`_. However, the compiler must recognize assignment of_

_the constant 0 to a pointer as assigning the null pointer. This also applies to comparing a pointer against the constant 0:_

_The compiler interprets it as a test to see if the pointer is null._

In your three-entry list, you can mark its end by storing the null pointer in

:

You see in Chapter 12, “The Preprocessor,” how this assignment statement can be made a bit more

readable.

The type cast operator is used to cast the constant 0 to the appropriate type (“pointer to

”). It’s not required, but makes the statement more readable.

Figure 10.8 depicts the linked list from Program 10.6, with a

 pointer called

 pointing to the start of the list and the

 field set to the null pointer.

Figure 10.8 Linked list showing list pointer and terminating null.

Program 10.7 incorporates the concepts just described. The program uses a

 loop to sequence

through the list and display the

 member of each entry in the list.

```
Program 10.7 Traversing a Linked List
```

**Click here to view code image**

```
Program 10.7 Output
```

The program defines the variables

,

, and

 and the pointer variable

, which

is initially set to point to

, the first entry in the list. The next program statements link together the

three elements of the list, with the next member of

 set to the null pointer to mark the end of the list.

A

 loop is then set up to sequence through each element of the list. This loop is executed as

long as the value of

 is not equal to the null pointer. The

 call inside the

 loop displays the

 member of the entry currently pointed to by

.

The statement that follows the

 call,

**Click here to view code image**

has the effect of taking the pointer from the

 member of the structure pointed to by

 and assigning it to

. So, the first time through the loop, this

statement takes the pointer contained in

 (remember,

 was initially set

pointing to

) and assigns it to

. Because this value is not null—it’s a pointer to

the

 structure

—the

 loop is repeated.

The second time through, the

 loop results in the display of

, which is

. The

 member of

 is then copied into

, and because you set this value to point to

,

 points to

 by the end of the second pass through the loop.

When the

 loop is executed the third time, the

 call displays the value of

 as

contained in

. At that point,

 (which is actually

) is

copied into

, and, because you set this member to the null pointer, the

 loop

terminates after it has been executed three times.

Trace through the operation of the

 loop just discussed, using a pencil and paper, if necessary,

to keep track of the values of the various variables. Understanding the operation of this loop is the key

to your understanding the operation of pointers in C. Incidentally, it should be noted that this same

 loop can be used to sequence through the elements of a list of _any_ size, provided the end of

the list is marked by the null pointer.

When working with actual linked lists in a program, you will not normally link together list entries

that have been explicitly defined like in the program examples in this section. You did that here just to

illustrate the mechanics of working with a linked list. In actual practice, you will typically ask the

system to give you memory for each new list entry and you will link it into the list while the program

is executing. This is done with a mechanism known as _dynamic memory allocation_, and is covered in

Chapter 16.

**The Keyword **`const`** and Pointers**

You have seen how a variable or an array can be declared as

 to alert the compiler as well as

the reader that the contents of a variable or an array will not be changed by the program. With

pointers, there are two things to consider: whether the pointer will be changed, and whether the value

that the pointer points to will be changed. Think about that for a second. Assume the following

declarations:

The pointer variable

 is set pointing to the variable . If the pointer variable is always set

pointing to , it can be declared as a

 pointer as follows:

(Read this as “

 is a constant pointer to a character.”) So, a statement like this:

**Click here to view code image**

causes the GNU C compiler to give a message like this:2

2. _Your compiler may give a different warning message, or no message at all._

**Click here to view code image**

Now if, instead, the location pointed to by

 will not change _through the pointer variable_

`charPtr`, that can be noted with a declaration as follows:

(Read this as “

 points to a constant character.”) Now of course, that doesn’t mean that the

value cannot be changed by the variable , which is what

 is set pointing to. It means,

however, that it won’t be changed with a subsequent statement like this:

**Click here to view code image**

which causes the GNU C compiler to issue a message like this:

**Click here to view code image**

In the case in which both the pointer variable and the location it points to will not be changed through

the pointer, the following declaration can be used:

**Click here to view code image**

The first use of

 says the contents of the location the pointer references will not be changed.

The second use says that the pointer itself will not be changed. Admittedly, this looks a little

confusing, but it’s worth noting at this point in the text.3

3. _The keyword_

_is not used in every program example where it can be employed; only in selected examples. Until you_

_are familiar with reading expressions such as previously shown, it can make understanding the examples more difficult._

**Pointers and Functions**

Pointers and functions get along quite well together. That is, you can pass a pointer as an argument to

a function in the normal fashion, and you can also have a function return a pointer as its result.

The first case cited previously, passing pointer arguments, is straightforward enough: The pointer is

simply included in the list of arguments to the function in the normal fashion. So, to pass the pointer

 from the previous program to a function called

, you can write

Inside the

 routine, the formal parameter must be declared to be a pointer to the

appropriate type:

**Click here to view code image**

The formal parameter

 can then be used in the same way as a normal pointer variable. One

thing worth remembering when dealing with pointers that are sent to functions as arguments: The

value of the pointer is copied into the formal parameter when the function is called. Therefore, any

change made to the formal parameter by the function does _not_ affect the pointer that was passed to the

function. But here’s the catch: Although the pointer cannot be changed by the function, the data

elements that the pointer references _can_ be changed! Program 10.8 helps clarify this point.

```
Program 10.8 Using Pointers and Functions
```

**Click here to view code image**

```
Program 10.8 Output
```

**Click here to view code image**

The function

 is defined to take as its argument a pointer to an integer. Inside the function, a

single statement is executed to set the integer pointed to by

 to the value

.

The

 routine defines an integer variable  with an initial value of

 and a pointer to an

integer called  that is set to point to . The program then displays the value of  and calls the

 function, passing the pointer  as the argument. As you can see from the second line of the

program’s output, the

 function did, in fact, change the value of  to

.

Now consider Program 10.9.

```
Program 10.9 Using Pointers to Exchange Values
```

**Click here to view code image**

```
Program 10.9 Output
```

**Click here to view code image**

The purpose of the

 function is to interchange the two integer values pointed to by its

two arguments. The function header

**Click here to view code image**

says that the

 function takes two integer pointers as arguments, and that the pointers

will not be changed by the function (the use of the keyword

).

The local integer variable

 is used to hold one of the integer values while the exchange is made.

Its value is set equal to the integer that is pointed to by

. The integer pointed to by

 is

then copied into the integer pointed to by

, and the value of

 is then stored in the integer

pointed to by

, thus making the exchange complete.

The

 routine defines integers

 and

 with values of `−` and

, respectively. Two

integer pointers,

 and

, are then defined and are set to point to

 and

, respectively. The

program then displays the values of

 and

 and calls the

 function, passing the two

pointers,

 and

, as arguments. The

 function exchanges the value contained in the

integer pointed to by

 with the value contained in the integer pointed to by

. Because

 points

to

, and

 to

, the values of

 and

 end up getting exchanged by the function. The output

from the second

 call verifies that the exchange worked properly.

The second call to

 is a bit more interesting. This time, the arguments that are passed

to the function are pointers to

 and

 that are manufactured right on the spot by applying the

address operator to these two variables. Because the expression

 produces a pointer to the

integer variable

, this is right in line with the type of argument that your function expects for the

first argument (a pointer to an integer). The same applies for the second argument as well. And as can

be seen from the program’s output, the

 function did its job and switched the values of

 and

 back to their original values.

You should realize that without the use of pointers, you could not have written your

function to exchange the value of two integers because you are limited to returning only a single value

from a function and because a function cannot permanently change the value of its arguments.  Study

Program 10.9 in detail. It illustrates with a small example the key concepts to be understood when

dealing with pointers in C.

Program 10.10 shows how a function can return a pointer. The program defines a function called

 whose purpose is to search through a linked list to find a specified value. When the

specified value is found, the program returns a pointer to the entry in the list. If the desired value is

not found, the program returns the null pointer.

```
Program 10.10 Returning a Pointer from a Function
```

**Click here to view code image**

```
Program 10.10 Output
```

**Click here to view code image**

```
200
Program 10.10 Output (Rerun)
```

**Click here to view code image**

```
400
Program 10.10 Output (Second Rerun)
```

**Click here to view code image**

```
300
```

The function header

**Click here to view code image**

specifies that the function

 returns a pointer to an

 structure and that it takes

such a pointer as its first argument and an integer as its second. The function begins by entering a

 loop to sequence through the elements of the list. This loop is executed until either

 is

found equal to one of the

 entries in the list (in which case the value of

 is

immediately returned) or until the null pointer is reached (in which case the

 loop is exited

and a null pointer is returned).

After setting up the list as in previous programs, the

 routine asks the user for a value to

locate in the list and then calls the

 function with a pointer to the start of the list

(

) and the value entered by the user (

) as arguments. The pointer that is

returned by

 is assigned to the

 pointer variable

. If

 is not null, the

 member pointed to by

 is displayed. This should be the

same as the value entered by the user. If

 is null, then a “Not found.” message is displayed.

The program’s output verifies that the values

 and

 were correctly located in the list, and the

value

 was not found because it did not, in fact, exist in the list.

The pointer that is returned by the

 function in the program does not seem to serve

any useful purpose. However, in more practical situations, this pointer might be used to access other

elements contained in the particular entry of the list. For example, you could have a linked list of your

dictionary entries from Chapter 9, “Character Strings.” Then, you could call the

function (or rename it

 as it was called in that chapter) to search the linked list of

dictionary entries for the given word. The pointer returned by the

 function could then be

used to access the

 member of the entry.

Organizing the dictionary as a linked list has several advantages. Inserting a new word into the

dictionary is easy: After determining where in the list the new entry is to be inserted, it can be done

by simply adjusting some pointers, as illustrated earlier in this chapter. Removing an entry from the

dictionary is also simple. Finally, as you learn in Chapter 16, this approach also provides the

framework that enables you to dynamically expand the size of the dictionary.

However, the linked list approach for the organization of the dictionary does suffer from one major

drawback: You cannot apply your fast binary search algorithm to such a list. This algorithm only

works with an array of elements that can be directly indexed. Unfortunately, there is no faster way to

search your linked list other than by a straight, sequential search because each entry in the list can

only be accessed from the previous one.

One way to glean the benefits of easy insertion and removal of elements, as well as fast search time,

is by using a different type of data structure known as a _tree_. Other approaches, such as using _hash_

_tables_, are also feasible. The reader is respectfully referred elsewhere—such as to _The Art of_

_Computer Programming, Volume 3, Sorting and Searching_ (Donald E. Knuth, Addison-Wesley)—

for discussion of these types of data structures, which can be easily implemented in C with the

techniques already described.

**Pointers and Arrays**

One of the most common uses of pointers in C is as pointers to arrays. The main reasons for using

pointers to arrays are ones of notational convenience and of program efficiency. Pointers to arrays

generally result in code that uses less memory and executes faster. The reason for this will become

apparent through our discussions in this section.

If you have an array of 100 integers called

, you can define a pointer called

,

which can be used to access the integers contained in this array with the statement

When you define a pointer that is used to point to the elements of an array, you don’t designate the

pointer as type “pointer to array”; rather, you designate the pointer as pointing to the type of element

that is contained in the array.

If you have an array of characters called

, you could similarly define a pointer to be used to

point to elements in

 with the statement

To set

 to point to the first element in the

 array, you simply write

The address operator is not used in this case because the C compiler treats the appearance of an array

name without a subscript as a pointer to the array. Therefore, simply specifying

 without a

subscript has the effect of producing a pointer to the first element of

 (see Figure 10.9).

Figure 10.9 Pointer to an array element.

An equivalent way of producing a pointer to the start of

 is to apply the address operator to

the first element of the array. Thus, the statement

can be used to serve the same purpose as placing a pointer to the first element of

 in the

pointer variable

.

To set

 to point to the first character inside the

 array, either the statement

or

can be used. Whichever statement you choose to use is strictly a matter of taste.

The real power of using pointers to arrays comes into play when you want to sequence through the

elements of an array. If

 is as previously defined and is set pointing to the first element

of

, the expression

can be used to access the first integer of the

 array, that is,

. To reference

 through the

 variable, you can add 3 to

 and then apply the

indirection operator:

In general, the expression

can be used to access the value contained in

.

So, to set

 to 27, you could obviously write the expression

or, using

, you could write

To set

 to point to the second element of the

 array, you can apply the address

operator to

 and assign the result to

:

If

 points to

, you can set it to point to

 by simply adding 1 to

the value of

:

This is a perfectly valid expression in C and can be used for pointers to _any_ data type.

So, in general, if  is an array of elements of type ,

 is of type “pointer to ,” and  and  are

integer constants or variables, the statement

sets

 to point to the first element of , and the expression

subsequently references the value contained in

. Furthermore, the statement

sets

 to point  elements farther in the array, _no matter what type of element is contained in the_

_array_.

The increment and decrement operators

 and

 are particularly handy when dealing with

pointers. Applying the increment operator to a pointer has the same effect as adding one to the pointer,

while applying the decrement operator has the same effect as subtracting one from the pointer. So, if

 is defined as a

 pointer and is set pointing to the beginning of an array of

s

called

, the statement

sets

 pointing to the next character in

, which is

. In a similar fashion, the

statement

sets

 pointing to the previous character in

, assuming, of course, that

 was

not pointing to the beginning of

 prior to the execution of this statement.

It is perfectly valid to compare two pointer variables in C. This is particularly useful when

comparing two pointers in the same array. For example, you can test the pointer

 to see

if it points past the end of an array containing 100 elements by comparing it to a pointer to the last

element in the array. So, the expression

is TRUE (nonzero) if

 is pointing past the last element in the

 array, and is

FALSE (zero) otherwise. Recall from previous discussions that you can replace the preceding

expression with its equivalent

because

 used without a subscript is a pointer to the beginning of the

 array.

(Remember, it’s the same as writing

.)

Program 10.11 illustrates pointers to arrays. The

 function calculates the sum of the

elements contained in an array of integers.

```
Program 10.11 Working with Pointers to Arrays
```

**Click here to view code image**

```
Program 10.11 Output
```

Inside the

 function, the constant integer pointer

 is defined and set

pointing immediately after the last element of

. A

 loop is then set up to sequence through

the elements of

. The value of

 is set to point to the beginning of

 when the loop is

entered. Each time through the loop, the element of

 pointed to by

 is added into

. The

value of

 is then incremented by the

 loop to set it pointing to the next element in

.

When

 points past the end of

, the

 loop is exited, and the value of

 is returned to

the calling routine.

**A Slight Digression About Program Optimization**

It is pointed out that the local variable

 was not actually needed by the function because

you could have explicitly compared the value of

 to the end of the array inside the

 loop:

**Click here to view code image**

The sole motivation for using

 was one of optimization. Each time through the

 loop,

the looping conditions are evaluated. Because the expression

 is never changed from

within the loop, its value is constant throughout the execution of the

 loop. By evaluating it once

_before_ the loop is entered, you save the time that would otherwise be spent reevaluating this

expression each time through the loop. Although there is virtually no savings in time for a 10-element

array, especially if the

 function is called only once by the program, there could be a

more substantial savings if this function were heavily used by a program for summing large-sized

arrays, for example.

The other issue to be discussed about program optimization concerns the very use of pointers

themselves in a program. In the

 function discussed earlier, the expression

 is

used inside the

 loop to access the elements in the array. Formerly, you would have written your

 function with a

 loop that used an index variable, such as , and then would have

added the value of

 into

 inside the loop. In general, the process of indexing an array

takes more time to execute than does the process of accessing the contents of a pointer. In fact, this is

one of the main reasons why pointers are used to access the elements of an array—the code that is

generated is generally more efficient. Of course, if access to the array is not generally sequential,

pointers accomplish nothing, as far as this issue is concerned, because the expression

 takes just as long to execute as does the expression

.

**Is It an Array or Is It a Pointer?**

Recall that to pass an array to a function, you simply specify the name of the array, as you did

previously with the call to the

 function. You should also remember that to produce a

pointer to an array, you need only specify the name of the array. This implies that in the call to the

 function, what was passed to the function was actually a _pointer_ to the array

. This is precisely the case and explains why you are able to change the elements of an array

from within a function.

But if it is indeed the case that a pointer to the array is passed to the function, then you might wonder

why the formal parameter inside the function isn’t declared to be a pointer. In other words, in the

declaration of

 in the

 function, why isn’t the declaration

used? Shouldn’t all references to an array from within a function be made using pointer variables?

To answer these questions, recall the previous discussion about pointers and arrays. As mentioned, if

 points to the same type of element as contained in an array called

, the

expression

 is in all ways equivalent to the expression

,

assuming that

 has been set to point to the beginning of

. What follows from this

is that you also can use the expression

 to reference the th element of the array

, and, in general, if  is an array of any type, the expression

 can always be

equivalently expressed in C as

.

As you can see, pointers and arrays are intimately related in C, and this is why you can declare

 to be of type “array of

s” inside the

 function _or_ to be of type “pointer to

.” Either declaration works just fine in the preceding program—try it and see.

If you are going to be using index numbers to reference the elements of an array that is passed to a

function, declare the corresponding formal parameter to be an array. This more correctly reflects the

use of the array by the function. Similarly, if you are using the argument as a pointer to the array,

declare it to be of type pointer.

Realizing now that you could have declared

 to be an

 pointer in the preceding program

example, and then could have subsequently used it as such, you can eliminate the variable

 from

the function and use

 instead, as shown in Program 10.12.

```
Program 10.12 Summing the Elements of an Array
```

**Click here to view code image**

```
Program 10.12 Output
```

The program is fairly self-explanatory. The first expression inside the

 loop was omitted because

no value had to be initialized before the loop was started. One point worth repeating is that when the

 function is called, a pointer to the

 array is passed, where it is called

inside the function. Changes to the value of

 (as opposed to the values referenced by

)

do not in any way affect the contents of the

 array. So, the increment operator that is applied

to

 is just incrementing a pointer to the array

, and not affecting its contents. (Of

course, you know that you _can_ change values in the array if you want to, simply by assigning values to

the elements referenced by the pointer.)

**Pointers to Character Strings**

One of the most common applications of using a pointer to an array is as a pointer to a character

string. The reasons are ones of notational convenience and efficiency. To show how easily pointers to

character strings can be used, write a function called

 to copy one string into

another. If you write this function using normal array indexing methods, the function might be coded as

follows:

**Click here to view code image**

The

 loop is exited before the null character is copied into the

 array, thus explaining the need

for the last statement in the function.

If you write

 using pointers, you no longer need the index variable . A pointer

version is shown in Program 10.13.

```
Program 10.13 Pointer Version of
```

**Click here to view code image**

```
Program 10.13 Output
```

**Click here to view code image**

The

 function defines the two formal parameters

 and

 as character

pointers and not as character arrays as was done in the previous version of

. This

reflects how these two variables are used by the function.

A

 loop is then entered (with no initial conditions) to copy the string pointed to by

 into the

string pointed to by

. Each time through the loop, the

 and

 pointers are each incremented

by one. This sets the

 pointer pointing to the next character that is to be copied from the source

string and sets the

 pointer pointing to the location in the destination string where the next character

is to be stored.

When the

 pointer points to the null character, the

 loop is exited. The function then places

the null character at the end of the destination string.

In the

 routine, the

 function is called twice, the first time to copy the

contents of

 into

, and the second time to copy the contents of the constant

character string

 into

.

**Constant Character Strings and Pointers**

The fact that the call

**Click here to view code image**

works in the previous program implies that when a constant character string is passed as an argument

to a function, what is actually passed is a pointer to that character string. Not only is this true in this

case, but it also can be generalized by saying that _whenever_ a constant character string is used in C, it

is a pointer to that character string that is produced. So, if

 is declared to be a character

pointer, as in

then the statement

**Click here to view code image**

assigns to

 a _pointer_ to the constant character string

 Be

careful to make the distinction here between character pointers and character arrays, as the type of

assignment just shown is _not_ valid with a character array. So, for example, if

 is defined instead

to be an array of

s, with a statement such as

then you _could not_ write a statement such as

**Click here to view code image**

The _only_ time that C lets you get away with performing this type of assignment to a character array is

when initializing it, as in

**Click here to view code image**

Initializing the

 array in this manner does not have the effect of storing a pointer to the character

string

 inside

, but rather the actual characters themselves inside

corresponding elements of the

 array.

If

 is a character pointer, initializing

 with the statement

**Click here to view code image**

assigns to it a pointer to the character string

As another example of the distinction between character strings and character string pointers, the

following sets up an array called

, which contains _pointers_ to the names of the days of the

week.

**Click here to view code image**

The array

 is defined to contain seven entries, each a pointer to a character string. So

 contains a pointer to the character string

,

 contains a pointer to the

string

, and so on (see Figure 10.10). You could display the name of the third weekday,

for example, with the following statement:

Figure 10.10 Array of pointers.

**The Increment and Decrement Operators Revisited**

Up to this point, whenever you used the increment or decrement operator, it was the only operator that

appeared in the expression. When you write the expression

, you know that this has the effect of

adding 1 to the value of the variable . And as you have just seen, if  is a pointer to an array, this

has the effect of setting  to point to the next element of the array.

The increment and decrement operators can be used in expressions in which other operators also

appear. In such cases, it becomes important to know more precisely how these operators work.

So far, when you used the increment and decrement operators, you always placed them _before_ the

variables that were being incremented or decremented. So, to increment a variable , you simply

wrote

Actually, it also is perfectly valid to place the increment operator _after_ the variable, as follows:

Both expressions are perfectly valid and both achieve the same result—namely, of incrementing the

value of . In the first case, where the

 is placed before its operand, the increment operation is

more precisely identified as a _preincrement_. In the second case, where the

 is placed after its

operand, the operation is identified as a _postincrement_.

The same discussion applies to the decrement operator. So the statement

technically performs a _predecrement_ of , whereas the statement

performs a _postdecrement_ of . Both have the same net result of subtracting 1 from the value of .

It is when the increment and decrement operators are used in more complex expressions that the

distinction between the _pre-_ and _post-_ nature of these operators is realized.

Suppose you have two integers called  and . If you set the value of  to  and then write the

statement

the value that gets assigned to  is , and not  as you might expect. In the case of the preincrement

operator, the variable is incremented _before_ its value is used in the expression. So, in the preceding

expression, the value of  is first incremented from  to  and then its value is assigned to , as if the

following two statements had been written instead:

If you instead use the postincrement operator in the statement

then  is incremented _after_ its value has been assigned to . So, if  is  before the preceding

statement is executed,  is assigned to  and _then_  is incremented by 1, as if the statements

were used instead. As another example, if  is equal to 1, then the statement

has the effect of assigning the value of

 to  because the variable  is decremented before its

value is used to index into . The statement

used instead has the effect of assigning the value of

 to  because  is decremented after its

value has been used to index into .

As a third example of the distinction between the pre- and post- increment and decrement operators,

the function call

increments  and then sends its value to the

 function, whereas the call

increments  after its value has been sent to the function. So, if  is equal to 100, the first

call displays 101, whereas the second

 call displays 100. In either case, the value of  is

equal to 101 after the statement has executed.

As a final example on this topic before presenting Program 10.14, if

 is a character pointer,

the expression

first increments

 and then fetches the character it points to, whereas the expression

fetches the character pointed to by

 before its value is incremented. In either case, the

parentheses are not required because the  and

 operators have equal precedence but associate

from right to left.

Now go back to the

 function from Program 10.13 and rewrite it to incorporate the

increment operations directly into the assignment statement.

Because the

 and

 pointers are incremented each time after the assignment statement inside

the

 loop is executed, they should be incorporated into the assignment statement as post-increment

operations. The revised

 loop of Program 10.13 then becomes

Execution of the assignment statement inside the loop proceeds as follows. The character pointed to

by

 is retrieved and then

 is incremented to point to the next character in the source string.

The referenced character is then stored inside the location pointed to by

, and then

 is

incremented to point to the next location in the destination string.

Study the preceding assignment statement until you fully understand its operation. Statements of this

type are so commonly used in C programs, it’s important that you understand it completely before

continuing.

The preceding

 statement hardly seems worthwhile because it has no initial expression and no

looping expression. In fact, the logic would be better served when expressed in the form of a

loop. This has been done in Program 10.14. This program presents your new version of the

 function. The

 loop uses the fact that the null character is equal to the value

, as is commonly done by experienced C programmers.

```
Program 10.14 Revised Version of the
 Function
```

**Click here to view code image**

```
Program 10.14 Output
```

**Click here to view code image**

**Operations on Pointers**

As you have seen in this chapter, you can add or subtract integer values from pointers. Furthermore,

you can compare two pointers to see if they are equal or not, or if one pointer is less than or greater

than another pointer. The only other operation that is permitted on pointers is the subtraction of two

pointers of the same type. The result of subtracting two pointers in C is the number of elements

contained between the two pointers. So, if  points to an array of elements of any type and  points to

another element somewhere farther along in the same array, the expression

```
−
```

 represents the

number of elements between these two pointers. For example, if  points to some element in an array

, the statement

has the effect of assigning to the variable  (assumed here to be an integer variable) the index number

of the element inside  to which  points.4 Therefore, if  is set pointing to the hundredth element in

 by a statement such as

4. _The actual type of signed integer that is produced by subtracting two pointers (for example,_`int`_,_`long int`_, or_`long`

`long int`_) is_`ptrdiff_t`_, which is defined in the standard header file_`<stddef.h>`.

the value of  after the previous subtraction is performed is

.

As a practical application of this newly learned fact about pointer subtraction, take a look at a new

version of the

 function from Chapter 9.

In Program 10.15, the character pointer

 is used to sequence through the characters pointed to

by

 until the null character is reached. At that point,

 is subtracted from

 to

obtain the number of elements (characters) contained in the string. The program’s output verifies that

the function is working correctly.

```
Program 10.15 Using Pointers to Find the Length of a String
```

**Click here to view code image**

```
Program 10.15 Output
```

**Pointers to Functions**

Of a slightly more advanced nature, but presented here for the sake of completeness, is the notion of a

pointer to a function. When working with pointers to functions, the C compiler needs to know not only

that the pointer variable points to a function, but also the type of value returned by that function as

well as the number and types of its arguments. To declare a variable

 to be of type “pointer to

function that returns an

 and that takes no arguments,” the declaration

can be written. The parentheses around

 are required because otherwise the C compiler

treats the preceding statement as the declaration of a function called

 that returns a pointer to

an

 (because the function call operator

 has higher precedence than the pointer indirection

operator ).

To set your function pointer pointing to a specific function, you simply assign the name of the function

to it. So, if

 is a function that returns an

 and that takes no arguments, the statement

stores a pointer to this function inside the function pointer variable

. Writing a function name

without a subsequent set of parentheses is treated in an analogous way to writing an array name

without a subscript. The C compiler automatically produces a pointer to the specified function. An

ampersand is permitted in front of the function name, but it’s not required.

If the

 function has not been previously defined in the program, it is necessary to declare

the function before the preceding assignment can be made. So, a statement such as

is needed before a pointer to this function can be assigned to the variable

.

You can call the function that is indirectly referenced through a pointer variable by applying the

function call operator to the pointer, listing any arguments to the function inside the parentheses. For

example,

calls the function pointed to by

, storing the returned value inside the variable

.

One common application for pointers to functions is in passing them as arguments to other functions.

The standard C library uses this, for example, in the function

, which performs a “quicksort”

on an array of data elements. This function takes as one of its arguments a pointer to a function that is

called whenever

 needs to compare two elements in the array being sorted. In this manner,

 can be used to sort arrays of any type, as the actual comparison of any two elements in the

array is made by a user-supplied function, and not by the

 function itself. Appendix B, “The

Standard C Library,” goes into more detail about

 and contains an actual example of its use.

Another common application for function pointers is to create what is known as _dispatch_ tables. You

can’t store functions themselves inside the elements of an array. However, it is valid to store function

_pointers_ inside an array. Given this, you can create tables that contain pointers to functions to be

called. For example, you might create a table for processing different commands that will be entered

by a user. Each entry in the table could contain both the command name and a pointer to a function to

call to process that particular command. Now, whenever the user enters a command, you can look up

the command inside the table and invoke the corresponding function to handle it.

**Pointers and Memory Addresses**

Before ending this discussion of pointers in C, you should note the details of how they are actually

implemented. A computer’s memory can be conceptualized as a sequential collection of storage cells.

Each cell of the computer’s memory has a number, called an _address_, associated with it. Typically,

the first address of a computer’s memory is numbered 0. On most computer systems, a “cell” is called

a _byte_.

The computer uses memory for storing the instructions of your computer program, and also for storing

the values of the variables that are associated with a program. So, if you declare a variable called

 to be of type

, the system assigns location(s) in memory to hold the value of

while the program is executing. This location might be at address 500, for example, inside the

computer’s memory.

Luckily, one of the advantages of higher-level programming languages such as C is that you don’t need

to concern yourself with the particular memory addresses that are assigned to variables—they are

automatically handled by the system. However, the knowledge that a unique memory address is

associated with each variable will help you to understand the way pointers operate.

When you apply the address operator to a variable in C, the value that is generated is the actual

address of that variable inside the computer’s memory. (Obviously, this is where the address operator

gets its name.) So, the statement

assigns to

 the address in the computer’s memory that has been assigned to the variable

. So, if

 is located at address 500 and contains the value

, this statement assigns the

value

 to

, as depicted in Figure 10.11.

Figure 10.11 Pointers and memory addresses.

The address of

 is shown in Figure 10.11 as

 because its actual value is irrelevant for this

example.

Applying the indirection operator to a pointer variable, as in the expression

has the effect of treating the value contained in the pointer variable as a memory address. The value

stored at that memory address is then fetched and interpreted in accordance with the type declared for

the pointer variable. So, if

 is of type pointer to

, the value stored in the memory address

given by

 is interpreted as an integer by the system. In our example, the value stored at

memory address 500 is fetched and interpreted as an integer. The result of the expression is 10, and is

of type

.

Storing a value in a location reference by a pointer, as in

proceeds in a like manner. The contents of

 is fetched and treated as a memory address. The

specified integer value is then stored at that address. In the preceding statement, the integer value of

 is, therefore, stored at memory address 500.

At times, system programmers must access particular locations inside the computer’s memory. In such

cases, this knowledge of the way that pointer variables operate proves helpful.

As you can see from this chapter, the pointer is a very powerful construct in C. The flexibility in

defining pointer variables extends beyond those illustrated in this chapter. For example, you can

define a pointer to a pointer, and even a pointer to a pointer to a pointer. These types of constructs are

beyond the scope of this book, although they are simply logical extensions of everything you’ve

learned about pointers in this chapter.

The topic of pointers is probably the hardest for novices to grasp. You should reread any sections of

this chapter that still seem unclear before proceeding. Solving the exercises that follow will also help

you to understand the material.

**Exercises**

**1.** Type in and run the 15 programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** Write a function called

 to insert a new entry into a linked list. Have the

procedure take as arguments a pointer to the list entry to be inserted (of type

as defined in this chapter), and a pointer to an element in the list _after_ which the new

 is

to be inserted.

**3.** The function developed in exercise 2 only inserts an element after an existing element in the

list, thereby preventing you from inserting a new entry at the front of the list. How can you use

this same function and yet overcome this problem? (_Hint:_ Think about setting up a special

structure to point to the beginning of the list.)

**4.** Write a function called

 to remove an

 from a linked list. The sole

argument to the procedure should be a pointer to the list. Have the function remove the entry

_after_ the one pointed to by the argument. (Why can’t you remove the entry pointed to by the

argument?) You need to use the special structure you set up in exercise 3 to handle the special

case of removing the first element from the list.

**5.** A _doubly linked list_ is a list in which each entry contains a pointer to the preceding entry in the

list as well as a pointer to the next entry in the list. Define the appropriate structure definition

for a doubly linked list entry and then write a small program that implements a small doubly

linked list and prints out the elements of the list.

**6.** Develop

 and

 functions for a doubly linked list that are

similar in function to those developed in previous exercises for a singly linked list. Why can

your

 function now take as its argument a direct pointer to the entry to be

removed from the list?

**7.** Write a pointer version of the

 function from Chapter 7, “Working with Functions.” Be

certain that pointers are exclusively used by the function, including index variables in the loops.

**8.** Write a function called

 to sort three integers into ascending order. (This function is

not to be implemented with arrays.)

**9.** Rewrite the

 function from Chapter 9 so that it uses a character pointer rather

than an array.

**10.** Rewrite the

 function from Chapter 9 to use character pointers instead

of arrays.

**11.** Given the definition of a

 structure as defined in this chapter, write a function called

 that takes a pointer to a

 structure as its argument and that updates the

structure to the following day (see Program 8.4).

**12.** Given the following declarations:

**Click here to view code image**

determine whether each

 call from the following sets is valid and produces the

same output as other calls from the set.

**Click here to view code image**

## 11. Operations on Bits

As mentioned on previous occasions, the C language was developed with systems programming

applications in mind. Pointers are the perfect case in point because they give the programmer an

enormous amount of control over and access into the computer’s memory. Along these same lines,

systems programmers frequently must get in and “twiddle with the bits” of particular computer words.

You will learn how to manipulate bits with C-programming operators, including

The bitwise AND operator

The bitwise inclusive OR operator

The bitwise exclusive OR operator

The ones complement operator

The left shift operator

The right shift operator

 Bit fields

**The Basics of Bits**

Recall from the discussions in the previous chapter the concept of a _byte_. On most computer systems,

a byte consists of eight smaller units called _bits_. A bit can assume either of two values:  or . So a

byte stored at address 1000 in a computer’s memory, for example, might be conceptualized as a string

of eight binary digits as shown:

The rightmost bit of a byte is known as the _least significant_ or _low-order_ bit, whereas the leftmost bit

is known as the _most significant_ or _high-order_ bit. If you treat the string of bits as an integer, the

rightmost bit of the preceding byte represents 20 or 1, the bit immediately to its left represents 21 or 2,

the next bit 22 or 4, and so on. Therefore, the preceding binary number represents the value 22 + 25 +

26 = 4 + 32 + 64 = 100 decimal.

The representation of negative numbers is handled slightly differently. Most computers represent such

numbers using a so-called “twos complement” notation. Using this notation, the leftmost bit represents

the _sign_ bit. If this bit is , the number is negative; otherwise, the bit is  and the number is positive.

The remaining bits represent the value of the number. In twos complement notation, the value `−` is

represented by all bits being equal to :

A convenient way to convert a negative number from decimal to binary is to first add 1 to the value,

express the absolute value of the result in binary, and then “complement” all the bits; that is, change

all 1s to 0s and 0s to 1s. So, for example, to convert -5 to binary, 1 is added, which gives -4; 4

expressed in binary is 00000100, and complementing the bits produces 11111011.

To convert a negative number from binary back to decimal, first complement all of the bits, convert

the result to decimal, change the sign of the result, and then subtract 1.

Given this discussion about twos complement representation, the largest positive number that can be

stored into _n_ bits is 2_n_−1−1. So in eight bits, you can store a value up to 27 − 1, or 127. Similarly, the

smallest negative number that can be stored into _n_ bits is −2_n_−1, which in an eight-bit byte comes to

−128. (Can you figure out why the largest positive and smallest negative values are not of the same

magnitude?)

On most of today’s processors, integers occupy four contiguous bytes, or 32 bits, in the computer’s

memory. The largest positive value that can, therefore, be stored into such an integer is 231−1 or

2,147,483,647, whereas the smallest negative number that can be stored is −2,147,483,648.

In Chapter 3, “Variables, Data Types, and Arithmetic Expressions,” you were introduced to the

 modifier and learned that it could be used to effectively increase the range of a variable.

This is because the leftmost bit is no longer needed to store the sign of the number because you are

only dealing with positive integers. This “extra” bit is used to increase the magnitude of the value

stored in that variable by a factor of 2. More precisely, _n_ bits can now be used to store values up to

`n``−`. On a machine that stores integers in 32 bits, this means that unsigned integers can range in value

from  through

.

**Bit Operators**

Now that you have learned some preliminaries, it’s time to discuss the various bit operators that are

available. Table 11.1 lists the C operators you can use to manipulate bits.

**Table 11.1**** Bit operators**

All the operators listed in Table 11.1, with the exception of the ones complement operator , are

binary operators and as such take two operands. Bit operations can be performed on any type of

integer value in C—be it

,

,

,

, and

 or

—and on

characters, but cannot be performed on floating-point values.

**The Bitwise AND Operator**

When two values are ANDed in C, the binary representations of the values are compared bit by bit.

Each corresponding bit that is a  in the first value _and_ a  in the second value produces a  in the

corresponding bit position of the result; anything else produces a . If _b1_ and _b2_ represent

corresponding bits of the two operands, then the following table, called a _truth table_, shows the

result of _b1_ ANDed with _b2_ for all possible values of _b1_ and _b2_.

**Click here to view code image**

So, for example, if

 and

 are defined as

, and

 is set equal to

 and

 is set

equal to

, then the C statement

assigns the value  to

. This can be more easily seen by treating the values of

,

, and

 as

binary numbers. Assume that you are dealing with a

 size of 16 bits.

**Click here to view code image**

If you think about the way the logical AND operator

 works (true only if both operands are true),

you will be able to more easily remember the way the bitwise AND operator works. Incidentally,

make sure that you don’t get these two operators confused! The logical AND operator

 is used in

logical expressions for producing a true/false result; it does not perform a bitwise AND.

Bitwise ANDing is frequently used for masking operations. That is, this operator can be used to

easily set specific bits of a data item to . For example, the statement

assigns to

 the value of

 bitwise ANDed with the constant 3. This has the effect of setting all of

the bits in

, other than the rightmost two bits, to , and of preserving the rightmost two bits from

.

As with all binary arithmetic operators in C, the binary bit operators can also be used as assignment

operators by tacking on an equal sign. So the statement

performs the same function as

and has the effect of setting all but the rightmost four bits of

 to .

When using constants in performing bitwise operations, it is usually more convenient to express the

constants in either octal or hexadecimal notation. The choice as to which to use is usually influenced

by the size of the data with which you are dealing. For example, when dealing with 32-bit computers,

hexadecimal notation is often used because 32 is an even multiple of 4 (the number of bits in a

hexadecimal digit).

Program 11.1 is presented to illustrate the bitwise AND operator. Because you are dealing with only

positive values in this program, all integers have been declared as unsigned int variables.

```
Program 11.1 The Bitwise AND Operator
```

**Click here to view code image**

```
Program 11.1 Output
```

Recall that if an integer constant has a leading 0, it represents an octal (base 8) constant in C.

Therefore, the three

s,

,

, and

, are given initial _octal_ values

of

,

, and

, respectively. Recall also from Chapter 3 that if a  or  follows an

integer constant, it is treated as unsigned.

The first

 call displays octal

 as the result of bitwise ANDing

 with

. The

following depicts how this value was calculated:

**Click here to view code image**

Only the rightmost nine bits of the previous values are shown because all bits to the left are . The

binary numbers have been arranged in groups of three bits to make it easier to translate back and forth

between binary and octal.

The second

 call results in the display of octal

, which is the result of ANDing

with itself. By definition, any quantity _x_, when ANDed with itself, produces _x_.

The third

 call displays the result of ANDing

,

, and

 together. The

operation of bitwise ANDing is such that it makes no difference whether an expression such as

 is evaluated as

 or as

, but for the record, evaluation

proceeds from left to right. It is left as an exercise to you to verify that the displayed result of octal

 is the correct result of ANDing

 with

 with

.

The final

 call has the effect of extracting the rightmost bit of

. This is actually

another way of testing if an integer is even or odd because that rightmost bit of any odd integer is

and of any even integer is . Therefore when the

 statement

is executed, the expression is true if

 is odd (because the result of the AND operation is )

and false if it is even (because the result of the AND operation is ). (_Note:_ On machines that use a

ones complement representation for numbers, this does not work for negative integers.)

**The Bitwise Inclusive-OR Operator**

When two values are bitwise Inclusive-ORed in C, the binary representation of the two values are

once again compared bit by bit. This time, each bit that is a  in the first value _or_ a  in the second

value produces a  in the corresponding bit of the result. The truth table for the Inclusive-OR

operator is shown next.

**Click here to view code image**

So, if

 is an

 equal to octal

 and

 is an

 equal to octal

, then a bitwise Inclusive-OR of

 and

 produces a result of octal

 as shown:

**Click here to view code image**

As was pointed out with the bitwise AND operator, be sure to not confuse the operation of bitwise

ORing () with that of logical ORing (

), the latter operation being used to determine if either of

two logical values is true.

Bitwise Inclusive-ORing, frequently called just bitwise ORing, is used to set some specified bits of a

word to . For example, the statement

sets the three rightmost bits of

 to , regardless of the state of these bits before the operation was

performed. Of course, you could have used a special assignment operator in the statement, as follows:

Presentation of a program example illustrating the use of the Inclusive-OR operator is deferred until

later in this chapter.

**The Bitwise Exclusive-OR Operator**

The bitwise Exclusive-OR operator, which is often called the XOR operator, works as follows: For

corresponding bits of the two operands, if either bit is a —but not both—the corresponding bit of

the result is a ; otherwise it is a . The truth table for this operator is as shown.

**Click here to view code image**

If

 and

 were set equal to octal

 and octal

, respectively, then the result of

Exclusive-ORed with

 would be octal

, as illustrated:

**Click here to view code image**

One interesting property of the Exclusive-OR operator is that any value Exclusive-ORed with itself

produces . Historically, this trick was often used by assembly language programmers as a fast way

to set a value to  or to compare two values to see if they were equal. This method is not

recommended for use in C programs, however, as it doesn’t save time and most likely makes the

program more obscure.

Another interesting application of the Exclusive-OR operator is that it can be used to effectively

exchange two values without the need for an extra memory location. You know that you would

normally interchange two integers called

 and

 with a sequence of statements such as

Using the Exclusive-OR operator, you can exchange values without the need of the temporary storage

location:

It is left as an exercise to you to verify that the previous statements do in fact succeed in interchanging

the values of

 and

.

**The Ones Complement Operator**

The ones complement operator is a unary operator, and its effect is to simply “flip” the bits of its

operand. Each bit of the operand that is a  is changed to a , and each bit that is a  is changed to a

. The truth table is shown next simply for the sake of completeness.

If

 is a

 that is 16 bits long, and is set equal to octal

, then taking the ones

complement of this value produces a result of octal

:

**Click here to view code image**

The ones complement operator () should not be confused with the arithmetic minus operator (`−`) or

with the logical negation operator (). So if

 is defined as an

, and set equal to , then `−`

still results in . If you apply the ones complement operator to

, you end up with

 being set to

all ones, which is `−` when treated as a signed value in twos complement notation. Finally, applying

the logical negation operator to

 produces the result true () because

 is false ().

The ones complement operator is useful when you don’t know the precise bit size of the quantity that

you are dealing with in an operation. Its use can help make a program more portable—in other words,

less dependent on the particular computer on which the program is running and, therefore, easier to

get running on a different machine. For example, to set the low-order bit of an

 called

 to ,

you can AND

 with an

 consisting of all s except for a single  in the rightmost bit. So a

statement in C such as

works fine on machines in which an integer is represented by 32 bits.

If you replace the preceding statement with

 gets ANDed with the correct value on any machine because the ones complement of  is

calculated and consists of as many leftmost one bits as are necessary to fill the size of an

 (31

leftmost bits on a 32-bit integer system).

Program 11.2 summarizes the various bitwise operators presented thus far. Before proceeding,

however, it is important to mention the precedences of the various operators. The AND, OR, and

Exclusive-OR operators each have lower precedence than any of the arithmetic or relational

operators, but higher precedence than the logical AND and logical OR operators. The bitwise AND

is higher in precedence than the bitwise Exclusive-OR, which in turn is higher in precedence than the

bitwise OR. The unary ones complement operator has higher precedence than _any_ binary operator.

For a summary of these operator precedences, see Appendix A, “C Language Summary.”

```
Program 11.2 Illustrate Bitwise Operators
```

**Click here to view code image**

```
Program 11.2 Output
```

**Click here to view code image**

You should work out each of the operations from Program 11.2 with a paper and pencil to verify that

you understand how the results were obtained. The program was run on a computer that uses 32 bits

to represent an

.

In the fourth

 call, it is important to remember that the bitwise AND operator has higher

precedence than the bitwise OR, because this fact influences the resulting value of the expression.

The fifth

 call illustrates DeMorgan’s rule, namely that

 is equal to

and that

 is equal to

. The sequence of statements that follow next in the

program verifies that the exchange operation works as discussed in “The Bitwise Exclusive-OR

Operator” section.

**The Left Shift Operator**

When a left shift operation is performed on a value, the bits contained in the value are literally shifted

to the left. Associated with this operation is the number of places (bits) that the value is to be shifted.

Bits that are shifted out through the high-order bit of the data item are lost, and s are always shifted

in through the low-order bit of the value. So if

 is equal to , then the expression

which can also be expressed as

results in  being shifted one place to the left, which results in  being assigned to

:

**Click here to view code image**

The operand on the left of the

 operator is the value to be shifted, whereas the operand on the right

is the number of bit positions by which the value is to be shifted. If you shift

 one more place to the

left, you end up with octal

 as the value of

:

**Click here to view code image**

Left shifting actually has the effect of multiplying the value that is shifted by two. In fact, some C

compilers automatically perform multiplication by a power of two by left shifting the value the

appropriate number of places because shifting is a much faster operation than multiplication on most

computers.

A program example illustrating the left shift operator is presented after the right shift operator has

been described.

**The Right Shift Operator**

As implied from its name, the right shift operator

 shifts the bits of a value to the right. Bits shifted

out of the low-order bit of the value are lost. Right shifting an unsigned value always results in s

being shifted in on the left; that is, through the high-order bits. What is shifted in on the left for signed

values depends on the sign of the value that is being shifted and also on how this operation is

implemented on your computer system. If the sign bit is  (meaning the value is positive), s are

shifted in regardless of which machine you are running. However, if the sign bit is , on some

machines s are shifted in, and on others s are shifted in. This former type of operation is known as

an _arithmetic_ right shift, whereas the latter is known as a _logical_ right shift.

Never make any assumptions about whether a system implements an arithmetic or a logical right shift.

A program that shifts signed values right might work correctly on one system but fail on another due to

this type of assumption.

If

 is an

, which is represented in 32 bits, and

 is set equal to hexadecimal

F777EE22, then shifting

 one place to the right with the statement

sets

 equal to hexadecimal 7BBBF711.

**Click here to view code image**

If

 were declared to be a (signed)

, the same result would be produced on some

computers; on others, the result would be FBBBF711 if the operation were performed as an

arithmetic right shift.

It should be noted that the C language does not produce a defined result if an attempt is made to shift a

value to the left or right by an amount that is greater than or equal to the number of bits in the size of

the data item. So, on a machine that represents integers in 32 bits, for example, shifting an integer to

the left or right by 32 or more bits is not guaranteed to produce a defined result in your program. You

should also note that if you shift a value by a negative amount, the result is also undefined.

**A Shift Function**

Now, it’s time to put the left and right shift operators to work in an actual program example, as shown

in Program 11.3. Some computers have a single machine instruction to shift a value to the left if the

shift count is positive and to the right if the shift count is negative. Now, write a function in C to

mimic this type of operation. You can have the function take two arguments: the value to be shifted

and the shift count. If the shift count is positive, the value is shifted left the designated number of

places; otherwise, the value is shifted right the number of places as specified by the absolute value of

the shift count.

```
Program 11.3 Implementing a Shift Function
```

**Click here to view code image**

```
Program 11.3 Output
```

The

 function shown in Program 11.3 declares the type of the argument

 to be

, thus ensuring that a right shift of

 will be zero filled; in other words,

performed as a logical right shift.

If the value of , which is the shift count, is greater than zero, the function shifts

 left  bits. If

 is negative (or zero), the function performs a right shift, where the number of places that

 is

shifted is obtained by negating the value of .

The first call to the

 function from the

 routine specifies that the value of

 is to

be left shifted five bits. The

 call that displays the result of the call to the

function also displays the result of directly shifting

 left five places so that these values can be

compared.

The second call to the

 function has the effect of shifting

 six places to the right. The

result returned by the function is identical to the result obtained by directly shifting

 to the right six

places, as verified by the program’s output.

In the third call to

, a shift count of zero is specified. In this case, the shift function

performs a right shift of value by zero bits, which, as you can see from the program’s output, has no

effect on the value.

The final

 call illustrates nested function calls to the

 function. The innermost

call to

 is executed first. This call specifies that

 is to be shifted right three places. The

result of this function call, which is

, is then passed to the

 function to be shifted

to the left three places. As you can see from the program’s output, this has the net effect of setting the

low-order three bits of

 to . (Of course, you know by now that this could also have been done by

simply ANDing

 with

.)

**Rotating Bits**

For the next program example, which ties together some of the bit operations presented in this

chapter, you will develop a function to rotate a value to the left or right. The process of rotation is

similar to shifting, except that when a value is rotated to the left, the bits that are shifted out of the

high-order bits are shifted back into the low-order bits. When a value is rotated to the right, the bits

that are shifted out of the low-order bits of the value are shifted back into the high-order bits. So, if

you are dealing with 32-bit unsigned integers, the value hexadecimal 80000000 rotated to the left by

one bit produces hexadecimal 00000001 because the 1 from the sign bit that is normally lost by a left

shift of one bit is brought around and shifted back into the low-order bit.

Your function takes two arguments: the first, the value to be rotated, and the second, the number of bits

by which the object is to be rotated. If this second argument is positive, you rotate the value to the

left; otherwise, you rotate the value to the right.

You can adopt a fairly straightforward approach to implementing your rotate function. For example, to

compute the result of rotating  to the left by  bits, where  is of type

 and  ranges from 0 to

the number of bits in an

 minus 1, you can extract the leftmost  bits of , shift  to the left by

bits, and then put the extracted bits back into  at the right. A similar algorithm also can be used to

implement the right rotate function.

Program 11.4 implements the

 function using the algorithm described previously. This

function makes the assumption that an

 uses 32 bits on the computer. Exercises at the end of the

chapter show one way to write this function so that this assumption does not have to be made.

```
Program 11.4 Implementing a Rotate Function
```

**Click here to view code image**

```
Program 11.4 Output
```

The function first ensures that the shift count, , is valid. The code

checks first to see if  is positive. If it is, the value of  modulo the size of an

 (assumed to be 32

in this example) is calculated and stored back inside . This places the shift count in the range of 0

through 31. If  is negative, its value is negated before the modulus operator is applied. This is done

because C does not define the sign of the result of applying the modulus operator to a negative value.

Your machine can produce either a positive or negative result. By negating the value first, you ensure

the result is positive. You then apply the unary minus operator to the result to turn it negative again;

that is, within the range of values −31 through 0.

If the adjusted shift count is 0, the function simply assigns

 to

. Otherwise, it

proceeds with the rotation.

An -bit rotation to the left is divided into three steps by the function. First, the  leftmost bits of

 are extracted and shifted to the right. This is done by shifting

 to the right by the size

of an

 (in our case, 32) minus . Next,

 is shifted  bits to the left, and finally, the

extracted bits are ORed back in. A similar procedure is followed to rotate

 to the right.

In the

 routine, note the use of hexadecimal notation for a change. The first call to the

 function specifies that the value of

 is to be rotated eight bits to the left. As can be

seen from the program’s output, the hexadecimal value cdef00ab is returned by the

function, which is in fact abcdef00 rotated to the left eight bits.

The second call to the

 function has the effect of rotating the value of

 16 bits to the

right.

The next two calls to the

 function do similar things with the value of

 and are fairly

self-explanatory. The next-to-last call to

 specifies a rotate count of 0. The program’s

output verifies that in such a case the function simply returns the value unchanged.

The final call to

 specifies a left rotate 44 places. This has the net effect of rotating the

value left 12 bits (44 % 32 is 12).

**Bit Fields**

With the bit operators discussed previously, you can proceed to perform all sorts of sophisticated

operations on bits. Bit operations are frequently performed on data items that contain packed

information. Just as a

 can be used to conserve memory space on some computers, so

can you pack information into the bits of a byte or word if you do not need to use the entire byte or

word to represent the data. For example, flags that are used for a Boolean true or false condition can

be represented in a single bit on a computer. Declaring a

 variable that will be used as a flag

uses eight bits (one byte) on most computers, and a

 variable is likely to use eight bits as well.

In addition, if you need to store many flags inside a large table, the amount of memory that is wasted

could become significant.

Two methods are available in C that can be used to pack information together to make better use of

memory. One way is to simply represent the data inside a normal

, for example, and then access

the desired bits of the

 using the bit operators described in the previous sections. Another way is

to define a structure of packed information using a C construct known as a _bit field_.

To illustrate how the first method can be used, suppose you want to pack five data values into a word

because you have to maintain a very large table of these values in memory. Assume that three of these

data values are flags, which you call

,

, and

; the fourth value is an integer called

,

which ranges from  to

; and the final value is an integer called

, which ranges from  to

.

Storing the values of the flags

,

, and

 only requires three bits of storage, one bit for the

true/false value of each flag. Storing the value of the integer

, which ranges from  to

,

requires eight bits of storage. Finally, storing the value of the integer

, which can assume a

value from  to

, requires 18 bits. Therefore, the total amount of storage needed to store the

five data values,

,

,

,

, and

, is 29 bits. You could define an integer variable that

could be used to contain all five of these values, as in

and could then arbitrarily assign specific bits or _fields_ inside

 to be used to store the

five data values. One such assignment is depicted in Figure 11.1, which assumes that the size of

 is 32 bits.

Figure 11.1 Bit field assignments in

.

Note that

 has three unused bits. You can now apply the correct sequence of bit

operations to

 to set and retrieve values to and from the various fields of the integer.

For example, you can set the

 field of

 to  by shifting the value  the

appropriate number of places to the left and then ORing it into

:

or you can set the

 field to the value , where  is between  and

, by the statement

To ensure that  is between  and

, you can AND it with 0xff before it is shifted.

Of course, the preceding statements only work if you know that the

 field is zero; otherwise, you

must zero it first by ANDing it with a value (frequently called a mask) that consists of s in the eight

bit locations of the

 field and s everywhere else:

To save yourself the bother of having to explicitly calculate the preceding mask, and also to make the

operation independent of the size of an integer, you could instead use the following statement to set

the

 field to zero:

Combining the statements described previously, you can set the

 field of

 to the

value contained in the eight low-order bits of , irrespective of any value previously stored in this

field, with the following statement:

**Click here to view code image**

In the preceding code, some of the parentheses are superfluous but were added to aid readability.

You can see how complex the preceding expression is for accomplishing the relatively simple task of

setting the bits in the

 field to a specified value. Extracting a value from one of these fields is

not as bad: The field can be shifted into the low-order bits of the word and then ANDed with a mask

of the appropriate bit length. So, to extract the

 field of

 and assign it to , the

statement

**Click here to view code image**

does the trick.

The C language does provide a more convenient way of dealing with bit fields. This method uses a

special syntax in the structure definition that allows you to define a field of bits and assign a name to

that field. Whenever the term “bit fields” is applied to C, it is this approach that is referenced.

To define the bit field assignments previously mentioned, you can define a structure called

, for example, as follows:

**Click here to view code image**

The structure

 is defined to contain six members. The first member is not named.

The

 specifies three unnamed bits. The second member, called

, is also an

.

The

 that immediately follows the member name specifies that this member is to be stored in one

bit. The flags

 and

 are similarly defined as being a single bit in length. The member

 is

defined to occupy eight bits, whereas the member

 is defined as being 18 bits

.

The C compiler automatically packs the preceding bit field definitions together. The nice thing about

this approach is that the fields of a variable defined to be of type

 can now be

referenced in the same convenient way normal structure members are referenced. So, if you declare a

variable called

 as follows:

**Click here to view code image**

you could easily set the

 field of

 to  with the simple statement

or you could set this field to the value of  with the similar statement

In this last case, you need not worry about whether the value of  is too large to fit into the

field; only the low-order eight bits of  will be assigned to

.

Extraction of the value from a bit field is also automatically handled, so the statement

extracts the

 field from

 (automatically shifting it into the low-order bits as

required) and assigns it to .

Bit fields can be used in normal expressions and are automatically converted to integers. So the

statement

**Click here to view code image**

is perfectly valid, as is

which tests if flag

 is true or false. One thing worth noting about bit fields is that there is no

guarantee whether the fields are internally assigned from left to right or from right to left. This should

not present a problem unless you are dealing with data that was created by a different program or by a

different machine. In such cases, you must know how the bit fields are assigned and make the

declarations appropriately. You could have defined the structure

 as

**Click here to view code image**

to achieve the same representation on a machine that assigns fields from right to left as depicted in

Figure 11.1. Never make any assumptions about how structure members—whether they contain bit

field members or not—are stored.

You can also include normal data types within a structure that contains bit fields. So if you want to

define a structure that contained an

, a

, and two one-bit flags, the following definition is

valid:

**Click here to view code image**

Certain points are worth mentioning with respect to bit fields. They can only be declared to be of

integer or

 type. If just

 is used in the declaration, it’s implementation dependent whether

this is interpreted as a signed or unsigned value. To play it safe, use the explicit declarations

 or

. A bit field cannot be dimensioned; that is, you cannot have an

array of fields, such as

. Finally, you cannot take the address of a bit field, and,

therefore, there is obviously no such thing as a type “pointer to bit field.”

Bit fields are packed into _units_ as they appear in the structure definition, where the size of a _unit_ is

defined by the implementation and is most likely a word.

The C compiler does _not_ rearrange the bit field definitions to try to optimize storage space.

A final point concerning the specification of fields concerns the special case of an unnamed field of

length 0. This can be used to force alignment of the next field in the structure at the start of a unit

boundary.

This concludes the discussion of bit operations in C. You can see how much power and flexibility the

C language provides for the efficient manipulation of bits. Operators are conveniently provided in the

language for performing bitwise AND, Inclusive-OR, Exclusive-OR, ones complement, and left and

right shift operations. A special bit field format enables you to allocate a specified number of bits for

a data item and to easily set and retrieve its value without having to use masking and shifting.

See Chapter 13, ”Extending Data Types with the Enumerated Data Type, Type Definitions, and Data

Type Conversions,” for a discussion on what happens when you perform bitwise operations between

two values of differing integral types, for example between an

 and a

.

Before proceeding to the next chapter, try the following exercises to test your understanding of bit

operations in C.

**Exercises**

**1.** Type in and run the four programs presented in this chapter. Compare the output produced by

each program with the output presented after each program in the text.

**2.** Write a program that determines whether your particular computer performs an arithmetic or a

logical right shift.

**3.** Given that the expression

 produces an integer that contains all 1s, write a function called

 that returns the number of bits contained in an

 on your particular machine.

**4.** Using the result obtained in exercise 3, modify the

 function from Program 11.4 so

that it no longer makes any assumptions about the size of an

.

**5.** Write a function called

 that takes two arguments: an

 and a

bit number . Have the function return 1 bit number  if it is on inside the word, and  if it is

off. Assume that bit number  references the leftmost bit inside the integer. Also write a

corresponding function called

 that takes two arguments: an

 and

a bit number . Have the function return the result of turning bit  on inside the integer.

**6.** Write a function called

 that looks for the occurrence of a specified

pattern of bits inside an

. The function should take three arguments and should

be called as shown:

**Click here to view code image**

The function searches the integer

, starting at the leftmost bit, to see if the rightmost

bits of

 occur in

. If the pattern is found, have the function return the number

of the bit at which the pattern begins, where the leftmost bit is bit number . If the pattern is not

found, then have the function return `−`. So, for example, the call

**Click here to view code image**

causes the

 function to search the number 0xe1f4 ( = 1110 0001 1111

0100 binary ) for the occurrence of the three-bit pattern 0x5 (= 101 binary). The function returns

 to indicate that the pattern was found in the source beginning with bit number

.

Make certain that the function makes no assumptions about the size of an

 (see exercise 3 in

this chapter).

**7.** Write a function called

 to extract a specified set of bits. Have it take three

arguments: the first an

, the second an integer starting bit number, and the third

a bit count. Using the convention that bit numbering starts at  with the leftmost bit, extract the

specified number of bits from the first argument and return the result. So the call

extracts the three leftmost bits from . The call

extracts five bits starting with the fourth bit in from the left.

**8.** Write a function called

 to set a specified set of bits to a particular value.

The function should take four arguments: a pointer to an

 in which the

specified bits are to be set; another

 containing the value to which the

specified bits are to be set, right adjusted in the

; a third

 that specifies

the starting bit number (with the leftmost bit numbered ); and a fourth

 specifying the size

of the field. So the call

has the effect of setting the five bits contained in , beginning with the third bit from the left (bit

number ), to . Similarly, the call

sets the eight leftmost bits of  to hexadecimal

.

Make no assumptions about the particular size of an

 (refer to exercise 3 in this chapter).

## 12. The Preprocessor

This chapter describes yet another unique feature of the C language that is not found in many other

higher-level programming languages. The C preprocessor provides the tools that enable you to

develop programs that are easier to develop, easier to read, easier to modify, and easier to port to

different computer systems. You can also use the preprocessor to literally customize the C language to

suit a particular programming application or to satisfy your own programming style. In this chapter,

you cover

 Creating your own constants and macros with the

 statement

 Building your own library files with the

 statement

 Making more powerful programs with the conditional

,

,

, and

 Statements

The preprocessor is a part of the C compilation process that recognizes special statements that might

be interspersed throughout a C program. As its name implies, the preprocessor actually analyzes these

statements before analysis of the C program itself takes place. Preprocessor statements are identified

by the presence of a pound sign, , which must be the first nonspace character on the line. As you will

see, preprocessor statements have a syntax that is slightly different from that of normal C statements.

Almost every program you’ve written to this point has used preprocessor directive, specifically the

 directive. There’s more you can do with that directive which will be covered later in

this chapter, but you begin by examining the

 statement.

**The **`#define`** Statement**

One of the primary uses of the

 statement is to assign symbolic names to program constants.

The preprocessor statement

defines the name

 and makes it equivalent to the value . The name

 can subsequently be

used anywhere in the program where the constant  could be used. Whenever this name appears, its

defined value of  is automatically substituted into the program by the preprocessor. For example,

you might have the following C statement that uses the defined name

:

This statement assigns the value of

 to

. You don’t need to concern yourself with the

actual value that you defined for

, but because you do know that it is defined as , the preceding

statement has the effect of assigning  to

. The preprocessor statement

defines the name

 and makes its subsequent use in the program equivalent to specifying the value .

Therefore, the statement

assigns the value of

 to

, and the statement

compares the value of

 against the defined value of

. Just about the only place that you

_cannot_ use a defined name is inside a character string; so the statement

sets

 pointing to the string

 and not to the string

A defined name is _not_ a variable. Therefore, you cannot assign a value to it, unless the result of

substituting the defined value is in fact a variable. Whenever a defined name is used in a program,

whatever appears to the right of the defined name in the

 statement gets automatically

substituted into the program by the preprocessor. It’s analogous to doing a search and replace with a

text editor; in this case, the preprocessor replaces all occurrences of the defined name with its

associated text.

Notice that the

 statement has a special syntax: There is no equal sign used to assign the

value  to

. Furthermore, a semicolon does _not_ appear at the end of the statement. Soon, you will

understand why this special syntax exists. But first, take a look at a small program that uses the

and

 defines as previously illustrated. The function

 in Program 12.1 simply returns

if its argument is even and

 if its argument is odd.

```
Program 12.1 Introducing the
 Statement
```

**Click here to view code image**

```
Program 12.1 Output
```

The

 statements appear first in the program. This is not required; they can appear _anywhere_

in the program. What is required is that a name be defined before it is referenced by the program.

Defined names do not behave like variables: There is no such thing as a local define. After a name

has been defined in a program, either inside or outside a function, it can subsequently be used

_anywhere_ in the program. Most programmers group their

 statements at the beginning of the

program (or inside an _include_ file1) where they can be quickly referenced and shared by more than

one source file.

1. _Read on to learn how defines can be set up inside special files that you can include in your program._

The defined name

 is frequently used by programmers to represent the null pointer.2

2.

_is already defined on your system inside a file named_

_. Again, include files are discussed in more detail_

_shortly._

By including a definition such as

in a program, you can then write more readable statements, such as

to set up a

 loop that will execute as long as the value of

 is not equal to the null

pointer.

As another example of the use of a defined name, suppose you want to write three functions to find the

area of a circle, the circumference of a circle, and the volume of a sphere of a given radius. Because

all these functions need to use the constant π, which is not a particularly easy constant to remember, it

makes sense to define the value of this constant once at the start of the program and then use this value

where needed in each function.3

3. _The identifier_`M_PI`_is already defined for you in the header file_`<math.h>`_. By including that file in your program, you_

_can use it directly in your programs._

Program 12.2 shows how a definition for this constant can be set up and used in a program.

```
Program 12.2 More on Working with Defines
```

**Click here to view code image**

```
Program 12.2 Output
```

**Click here to view code image**

The symbolic name

 is defined as the value 3.141592654 at the beginning of the program.

Subsequent use of the name

 inside the

,

, and

functions has the effect of causing its defined value to be automatically substituted at the appropriate

point.

Assignment of a constant to a symbolic name frees you from having to remember the particular

constant value every time you want to use it in a program. Furthermore, if you ever need to change the

value of the constant (if, perhaps, you find out that you are using the wrong value, for example), you

only have to change the value in one place in the program: in the

 statement. Without this

approach, you would have to otherwise search throughout the program and explicitly change the value

of the constant whenever it was used.

You might have realized that all the

 statements you have seen so far (

,

,

, and

) have been written in capital letters. The reason this is done is to visually distinguish a defined

value from a variable. Some programmers adopt the convention that all defined names be capitalized,

so that it becomes easy to determine when a name represents a variable and when it represents a

defined name. Another common convention is to prefix the defined value with the letter _k_. In that case,

the following characters of the name are not capitalized.

 and

 are two examples of defined names that adhere to this convention.

**Program Extendability**

Using a defined name for a constant value helps to make programs more readily extendable. For

example, when you define an array, you must specify the number of elements in the array—either

explicitly or implicitly (by specifying a list of initializers). Subsequent program statements will likely

use the knowledge of the number of elements contained inside the array. For example, if the array

 is defined in a program as follows:

there is a good chance that you will see statements in the program that use the fact that

contains 1,000 elements. For instance, in a

 loop

you would use the value

 as an upper bound for sequencing through the elements of the array. A

statement such as

might also be used in the program to test if an index value exceeds the maximum size of the array.

Now suppose that you had to increase the size of the

 array from 1,000 to 2,000

elements. This would necessitate changing all statements that used the fact that

contained 1,000 elements.

A better way of dealing with array bounds, which makes programs easier to extend, is to define a

name for the upper array bound. So, if you define a name such as

 with an

appropriate

 statement:

**Click here to view code image**

you can subsequently define the

 array to contain

 elements

with the following program line:

**Click here to view code image**

Statements that use the upper array bound can also make use of this defined name. To sequence

through the elements in

, for example, the

 statement

**Click here to view code image**

could be used. To test if an index value is greater than the upper bound of the array, you could write

**Click here to view code image**

and so on. The nicest thing about the preceding approach is that you can now easily change the size of

the

 array to 2,000 elements by simply changing the definition:

**Click here to view code image**

And if the program is written to use

 in all cases where the size of the

array was used, the preceding definition could be the only statement in the program that would have to

be changed.

**Program Portability**

Another nice use of the

 statement is that it helps to make programs more portable from one

computer system to another. At times, it might be necessary to use constant values that are related to

the particular computer on which the program is running. This might have to do with the use of a

particular computer memory address, a filename, or the number of bits contained in a computer word,

for example. You will recall that your

 function from Program 11.4 used the knowledge

that an

 contained 32 bits on the machine on which the program was executed.

If you want to execute this program on a different machine, on which an

 contained 64 bits, the

 function would not work correctly.4 Study the following code. In situations in which the

program _must_ be written to make use of machine-dependent values, it makes sense to isolate such

dependencies from the program as much as possible. The

 statement can help significantly

in this respect. The new version of the

 function would be easier to port to another machine,

even though it is a rather simple case in point. Here’s the new function:

4. _Of course, you can write the_`rotate`_function so that it determines the number of bits in an_`int`_by itself and, therefore, is_

_completely machine independent. Refer to exercises 3 and 4 at the end of __Chapter 11__, “__Operations on Bits__.”_

**Click here to view code image**

**More Advanced Types of Definitions**

A definition for a name can include more than a simple constant value. It can include an expression,

and, as you will see shortly, just about anything else!

The following defines the name

 as the product of

 and

:

**Click here to view code image**

You can subsequently use this defined name anywhere in a program where the expression

 would be valid. So you could have replaced the

 statement of the

 function from the previous program with the following statement, for example:

Whenever a defined name is encountered in a C program, _everything_ that appears to the right of the

defined name in the

 statement is literally substituted for the name at that point in the

program. So, when the C preprocessor encounters the name

 in the

 statement shown

previously, it substitutes for this name whatever appeared in the

 statement for this name.

Therefore,

 is literally substituted by the preprocessor whenever the defined

name

 occurs in the program.

The fact that the preprocessor performs a literal text substitution whenever the defined name occurs

explains why you don’t usually want to end your

 statement with a semicolon. If you did,

then the semicolon would also be substituted into the program wherever the defined name appeared.

If you had defined

 as

**Click here to view code image**

and then written

the preprocessor would replace the occurrence of the defined name

 with

. The

compiler would therefore see this statement as

**Click here to view code image**

after the preprocessor had made its substitution, which would result in a syntax error.

A preprocessor definition does not have to be a valid C expression in its own right—just so long as

wherever it is used the resulting expression is valid. For instance, the definition

is legitimate, even though what appears after

 is not a syntactically valid

expression. You can use your definition of

 in a statement such as

to shift the contents of  to the left eight bits and assign the result to . Of a much more practical

nature, you can set up the definitions

and then write expressions such as

and

You can even include a

 statement for the equality test:

and then write the statement

**Click here to view code image**

thus removing the very real possibility of mistakenly using a single equal sign for the equality test, as

well as improving the statement’s readability.

Although these examples illustrate the power of the

, you should note that it is commonly

considered poor programming practice to redefine the syntax of the underlying language in such a

manner. Moreover, it can make it harder for someone else to understand your code.

To make things even more interesting, a defined value can itself reference another defined value. So

the two defines

**Click here to view code image**

are perfectly valid. The name

 is defined in terms of the previously defined name

, thus

obviating the need to spell out the value

 again.

Reversing the order of the defines, as in

**Click here to view code image**

is also valid. The rule is that you can reference other defined values in your definitions provided

everything is defined at the time the defined name is _used_ in the program. For readability, it is

suggested that you don’t use a defined term until it has been defined, though.

Good use of defines often reduces the need for comments within the program. Consider the following

statement:

**Click here to view code image**

You know from previous programs in this book that the preceding expression tests whether the

variable

 is a leap year. Now consider the following define and the subsequent

 statement:

**Click here to view code image**

Normally, the preprocessor assumes that a definition is contained on a single line of the program. If a

second line is needed, the final character on the line must be a backslash character. This character

signals a continuation to the preprocessor and is otherwise ignored. The same holds true for more

than one continuation line; each line to be continued must be ended with a backslash character.

The preceding

 statement is far easier to understand than the one shown directly before it. There is

no need for a comment as the statement is self-explanatory. The purpose that the define

 serves is analogous to that served by a function. You could have used a call to a

function named

 to achieve the same degree of readability. The choice of which to

use in this case is completely subjective. Of course, the

 function could be made

more general than the preceding define because it could be written to take an argument. This would

enable you to test if the value of any variable were a leap year and not just the variable

 to

which the

 define restricts you. Actually, you _can_ write a definition to take one or

more arguments, which leads to our next point of discussion.

**Arguments and Macros**

 can be defined to take an argument called  as follows:

**Click here to view code image**

Unlike a function, you do not define the type of the argument  here because you are merely

performing a literal text substitution and not invoking a function.

Note that no spaces are permitted in the

 statement between the defined name and the left

parenthesis of the argument list.

With the preceding definition, you can write a statement such as

to test whether the value of

 were a leap year, or

**Click here to view code image**

to test whether the value of

 were a leap year. In the preceding statement, the definition

for

 would be directly substituted inside the

 statement, with the argument

 replacing  wherever it appeared in the definition. So the

 statement would actually

be seen by the compiler as

**Click here to view code image**

In C, definitions are frequently called _macros_. This terminology is more often applied to definitions

that take one or more arguments. An advantage of implementing something in C as a macro, as

opposed to as a function, is that in a macro, the type of the argument is not important. For example,

consider a macro called

 that simply squares its argument. The definition

enables you to subsequently write statements, such as

to assign the value of 2 to . The point to be made here is that  can be of type

,

, or

, for example, and the _same_ macro can be used. If

 were implemented as a function

that took an

 argument, for example, you couldn’t use it to calculate the square of a

value. One consideration about macro definitions, which might be relevant to your application:

Because macros are directly substituted into the program by the preprocessor, they inevitably use

more memory space than an equivalently defined function. On the other hand, because a function takes

time to call and to return, this overhead is avoided when a macro definition is used instead.

Although the macro definition for

 is straightforward, there is an interesting pitfall to avoid

when defining macros. As has been described, the statement

assigns the value of 2 to . What do you think would happen in the case of the statement

This statement does _not_ assign the value of

 to  as you would expect. Because the

preprocessor performs a literal text substitution of the argument into the macro definition, the

preceding expression would actually be evaluated as

which would obviously not produce the expected results. To handle this situation properly,

parentheses are needed in the definition of the

 macro:

**Click here to view code image**

Even though the preceding definition might look strange, remember that it is the entire expression as

given to the

 macro that is literally substituted wherever  appears in the definition. With

your new macro definition for

, the statement

is then correctly evaluated as

The conditional expression operator can be particularly handy when defining macros. The following

defines a macro called

 that gives the maximum of two values:

**Click here to view code image**

This macro enables you to subsequently write statements such as

which would assign to

 the maximum of

 and

. Parentheses were placed

around the entire

 definition to ensure that an expression such as

gets evaluated properly; and parentheses were individually placed around each argument to ensure

that expressions such as

get correctly evaluated. The bitwise

 operator has lower precedence than the  operator used in

the macro. Without the parentheses in the macro definition, the  operator would be evaluated before

the bitwise

, producing the incorrect result.

The following macro tests if a character is a lowercase letter:

**Click here to view code image**

and thereby permits expressions such as

to be written. You can even use this macro in a subsequent macro definition to convert an ASCII

character from lowercase to uppercase, leaving any nonlowercase character unchanged:

**Click here to view code image**

The program loop

**Click here to view code image**

would sequence through the characters pointed to by

, converting any lowercase characters

in the string to uppercase.5

5. _There are a host of functions in the library for doing character tests and conversions. For example,_`islower`_and_

`toupper`_serve the same purpose as the macros_`IS_LOWER_CASE`_and_`TO_UPPER`_. For more details, consult __Appendix_

_B__, “__The Standard C Library__.”_

**Variable Number of Arguments to Macros**

A macro can be defined to take an indeterminate or variable number of arguments. This is specified to

the preprocessor by putting three dots at the end of the argument list. The remaining arguments in the

list are collectively referenced in the macro definition by the special identifier

.

As an example, the following defines a macro called

 to take a variable number of

arguments:

**Click here to view code image**

Legitimate macro uses would include

**Click here to view code image**

as well as

**Click here to view code image**

In the first case, the output would be

And in the second case, if  had the value

 and  the value

, the output would be

The

 call in the first case gets expanded into

**Click here to view code image**

by the preprocessor, which also concatenates the adjacent character string constants together. So the

final

 call looks like this:

**Click here to view code image**

**The **`#`** Operator**

If you place a  in front of a parameter in a macro definition, the preprocessor creates a constant

string out of the macro argument when the macro is invoked. For example, the definition

causes the subsequent invocation

to be expanded into

by the preprocessor. The

 call

**Click here to view code image**

is therefore equivalent to

**Click here to view code image**

The preprocessor literally inserts double quotation marks around the actual macro argument. Any

double quotation marks or backslashes in the argument are preserved by the preprocessor. So

produces

A more practical example of the use of the  operator might be in the following macro definition:

**Click here to view code image**

This macro is used to display the value of an integer variable. If

 is an integer variable with a

value of

, the statement

is expanded into

**Click here to view code image**

which, after string concatenation is performed on the two adjacent strings, becomes

**Click here to view code image**

So the  operator gives you a means to create a character string out of a macro argument. Incidentally,

a space between the  and the parameter name is optional.

**The **`##`** Operator**

This operator is used in macro definitions to join two _tokens_ together. It is preceded (or followed) by

the name of a parameter to the macro. The preprocessor takes the actual argument to the macro that is

supplied when the macro is invoked and creates a single token out of that argument and whatever

token follows (or precedes) the

.

Suppose, for example, you have a list of variables

 through

. You can write a macro called

 that simply takes as its argument an integer value  through

 and that displays the

corresponding  variable as shown:

**Click here to view code image**

The portion of the define that reads

says to take the tokens that occur before and after the

 (the letter  and the argument ,

respectively) and make a single token out of them. So the call

is expanded into

The

 macro can even use the previously defined

 macro to get the variable name

as well as its value displayed:

**Click here to view code image**

The invocation

first expands into

and then into

**Click here to view code image**

and finally into

**The **`#include`** Statement**

After you have programmed in C for a while, you will find yourself developing your own set of

macros and functions that you will want to use in each of your programs. But instead of having to type

these macros into each new program you write, the preprocessor enables you to collect all your

definitions into a separate file and then _include_ the file and all its macros and user-defined functions

in your program, using the

 statement. These files normally end with the characters

and are referred to as _header_ or _include_ files.

Suppose you are writing a series of programs for performing various metric conversions. You might

want to set up some defines for all of the constants that you need to perform your conversions:

**Click here to view code image**

Suppose you entered the previous definitions into a separate file on the system called

.

Any program that subsequently needed to use any of the definitions contained in the

 file

could then do so by simply issuing the preprocessor directive

This statement must appear before any of the defines contained in

 are referenced and is

typically placed at the beginning of the source file. The preprocessor looks for the specified file on

the system and effectively copies the contents of the file into the program at the precise point that the

 statement appears. So, any statements inside the file are treated just as if they had been

directly typed into the program at that point.

The double quotation marks around the include filename instruct the preprocessor to look for the

specified file in one or more file directories (typically first in the same directory that contains the

source file, but the actual places the preprocessor searches are system dependent). If the file isn’t

located, the preprocessor automatically searches other _system_ directories as described next.

Enclosing the filename within the characters  and  instead, as in

causes the preprocessor to look for the include file in the special system include file directory or

directories. Once again, these directories are system dependent. On Unix systems (including Mac OS

X systems), the system include file directory is

, so the standard header file

 can be found in

.

To see how include files are used in an actual program example, type the six defines given previously

into a file called

. Then type in and run Program 12.3.

```
Program 12.3 Using the
 Statement
```

**Click here to view code image**

```
Program 12.3 Output
```

**Click here to view code image**

```
55.75
```

The preceding example is a rather simple one because it only shows a single defined value

(

) being referenced from the included file

. Nevertheless, the

point is well made: After the definitions have been entered into

, they can be used in any

program that uses an appropriate

 statement.

One of the nicest things about the include file capability is that it enables you to centralize your

definitions, thus ensuring that all programs reference the same value. Furthermore, errors discovered

in one of the values contained in the include file need only be corrected in that one spot, thus

eliminating the need to correct each and every program that uses the value. Any program that

references the incorrect value simply needs to be recompiled and does not have to be edited.

You can actually put anything you want in an include file—not just

 statements, as might

have been implied. Using include files to centralize commonly used preprocessor definitions,

structure definitions, prototype declarations, and global variable declarations is good programming

technique.

One last point to be made about include files in this chapter: Include files can be nested. That is, an

include file can itself include another file, and so on.

**System Include Files**

It was noted that the include file

 contains a define for

 and is often used for

testing to see whether a pointer has a null value. Earlier in this chapter, it was also noted that the

header file

 contains the definition

, which is set to an approximation for the value

of π.

The

 header file contains information about the I/O routines contained in the standard

I/O library. This header file is described in more detail in Chapter 15, “Input and Output Operations

in C.” You should include this file whenever you use any I/O library routine in your program.

Two other useful system include files are

 and

. The first file,

, contains system-dependent values that specify the sizes of various character and

integer data types. For instance, the maximum size of an

 is defined by the name

 inside

this file. The maximum size of an

 is defined by

, and so on.

The

 header file gives information about floating-point data types. For example,

 specifies the maximum floating-point number, and

 specifies the number of

decimal digits of precision for a

 type.

Other system include files contain prototype declarations for various functions stored inside the

system library. For example, the include file

 contains prototype declarations for the

library routines that perform character string operations, such as copying, comparing, and

concatenating.

For more details on these header files, consult Appendix B.

**Conditional Compilation**

The C preprocessor offers a feature known as _conditional compilation_. Conditional compilation is

often used to create one program that can be compiled to run on different computer systems. It is also

often used to switch on or off various statements in the program, such as debugging statements that

print out the values of various variables or trace the flow of program execution.

**The **`#ifdef`**, **`#endif`**, **`#else`**, and **`#ifndef`** Statements**

You were shown earlier in this chapter how you could make the

 function from Chapter 11

more portable. You saw there how the use of a

 would help in this regard. The definition

was used to isolate the dependency on the specific number of bits contained in an

.

It was noted in several places that this dependency does not have to be made at all because the

program can itself determine the number of bits stored inside an

.

Unfortunately, a program sometimes must rely on system-dependent parameters—on a filename, for

example—that might be specified differently on different systems or on a particular feature of the

operating system.

If you had a large program that had many such dependencies on the particular hardware and/or

software of the computer system (and this should be minimized as much as possible), you might end

up with many defines whose values would have to be changed when the program was moved to

another computer system.

You can help reduce the problem of having to change these defines when the program is moved and

can incorporate the values of these defines for each different machine into the program by using the

conditional compilation capabilities of the preprocessor. As a simple example, the statements

**Click here to view code image**

have the effect of defining

 to

 if the symbol

 has been previously

defined and to

 otherwise. As you can see here, you are allowed to put one or more

spaces after the  that begins a preprocessor statement.

The

,

, and

 statements behave as you would expect. If the symbol specified

on the

 line has been already defined—through a

 statement or through the

command line when the program is compiled—then lines that follow up to a

,

, or

 are processed by the compiler; otherwise, they are ignored.

To define the symbol

 to the preprocessor, the statement

or even just

suffices. Most compilers also permit you to define a name to the preprocessor when the program is

compiled by using a special option to the compiler command. The

 command line

defines the name

 to the preprocessor, causing all

 statements inside

 to evaluate as TRUE (note that the

 must be typed _before_ the program name

on the command line). This technique enables names to be defined _without_ having to edit the source

program.

A value can also be assigned to the defined name on the command line. For example,

**Click here to view code image**

invokes the

 compiler, defining the name

 to be the text

.

**Avoiding Multiple Inclusion of Header Files**

The

 statement follows along the same lines as the

. This statement is used the

same way the

 statement is used, except that it causes the subsequent lines to be processed if

the indicated symbol is _not_ defined. This statement is often used to avoid multiple inclusion of a file

in a program. For example, inside a header file, if you want to make certain it is included only once in

a program, you can define a unique identifier that can be tested later. Consider the sequence of

statements:

Suppose you typed this into a file called

. If you included this file in your program with

a statement like this:

the

 inside the file would test whether

 were defined. Because it wouldn’t

be, the lines between the

 and the matching

 would be included in the program.

Presumably, this would contain all of the statements that you want included in your program from this

header file. Notice that the very next line in the header file defines

. If an attempt were

made to again include the file in the program,

 would be defined, so the statements that

followed (up to the

, which presumably is placed at the very end of your header file) would

not be included in the program, thus avoiding multiple inclusion of the file in the program.

This method as shown is used in the system header files to avoid their multiple inclusion in your

programs. Take a look at some and see!

**The **`#if`** and **`#elif`** Preprocessor Statements**

The

 preprocessor statement offers a more general way of controlling conditional compilation.

The

 statement can be used to test whether a constant expression evaluates to nonzero. If the

result of the expression is nonzero, subsequent lines up to a

,

, or

 are

processed; otherwise, they are skipped. As an example of how this might be used, assume you define

the name

, which is set to  if the operating system is Macintosh OS, to  if the operating system is

Windows, to  if the operating system is Linux, and so on. You could write a sequence of statements

to conditionally compile statements based upon the value of

 as follows:

**Click here to view code image**

With most compilers, you can assign a value to the name

 on the command line using the

 option

discussed earlier. The command line

compiles

 with the name

 defined as . This causes the program to be compiled to

run under Windows.

The special operator

can also be used in

 statements. The set of preprocessor statements

and

does the same thing. The statements

**Click here to view code image**

define

 as

 if either

 or

 is defined and as

otherwise.

**The **`#undef`** Statement**

On some occasions, you might need to cause a defined name to become undefined. This is done with

the

 statement. To remove the definition of a particular

, you write

So the statement

removes the definition of

. Subsequent

 or

statements will evaluate as FALSE.

This concludes the discussion of the preprocessor. You have seen how the preprocessor can be used

to make programs easier to read, write, and modify. You’ve also seen how you can use include files

to group common definitions and declarations together into a file that can be shared among different

files. Some other preprocessor statements that weren’t described here are described in Appendix A,

“C Language Summary.”

In the next chapter, you’ll learn more about data types and type conversions. Before proceeding, try

the following exercises.

**Exercises**

**1.** Type in and run the three programs presented in this chapter, remembering to type in the

include file associated with Program 12.3. Compare the output produced by each program with

the output presented in the text.

**2.** Locate the system header files

,

, and

 on your

system (on Unix systems, look inside the

 directory). Examine the files to see

what’s in them.

**3.** Define a macro

 that gives the minimum of two values. Then write a program to test the

macro definition.

**4.** Define a macro

 that gives the maximum of three values. Write a program to test the

definition.

**5.** Write a macro

 to perform the identical purpose as the

 function of Program

11.3.

**6.** Write a macro

 that gives a nonzero value if a character is an uppercase

letter.

**7.** Write a macro

 that gives a nonzero value if a character is an alphabetic

character. Have the macro use the

 macro defined in the chapter text and the

 macro defined in exercise 6.

**8.** Write a macro

 that gives a nonzero value if a character is a digit

 through

. Use this macro in the definition of another macro

, which gives a nonzero

result if a character is a special character; that is, not alphabetic and not a digit. Be certain to

use the

 macro developed in exercise 7.

**9.** Write a macro

 that computes the absolute value of its argument. Make

certain that an expression such as

is properly evaluated by the macro.

**10.** Consider the definition of the

 macro from this chapter:

**Click here to view code image**

Could the following be used to display the values of the 100 variables

–

? Why or why

not?

**11.** Test the system library functions that are equivalent to the macros you developed in the

preceding three exercises. The library functions are called

,

, and

. You need to include the _system_ header file

 in your program in order

to use them.

## 13. Extending Data Types with the Enumerated Data Type, Type

## Definitions, and Data Type Conversions

This chapter introduces you to a data type that has not yet been described: the enumerated data type.

You also learn about the

 statement, which enables you to assign your own names to basic

data types or to derived data types. Finally, in this chapter you see the precise rules that are used by

the compiler in the conversion of data types in an expression. Although the three topics covered in

this chapter are diverse, understanding them is an important step in maximizing the power of data use

in your programs. The topics covered include

 Using enumerated data types

 Creating your own labels of C’s existing data types with the

 statement

 Converting existing data types to others

**Enumerated Data Types**

Wouldn’t it be nice if you could define a variable and specify the valid values that could be stored

into that variable? For example, suppose you had a variable called

 and you wanted to use

it to store only one of the primary colors,

,

, or

, and no other values. This type of

capability is provided by the enumerated data type.

An enumerated data type definition is initiated by the keyword

. Immediately following this

keyword is the name of the enumerated data type, followed by a list of identifiers (enclosed in a set of

curly braces) that define the permissible values that can be assigned to the type. For example, the

statement

**Click here to view code image**

defines a data type

. Variables declared to be of this data type can be assigned the

values

,

, and

 inside the program, _and no other values_. That’s the theory anyway!

An attempt to assign another value to such a variable causes some compilers to issue an error

message. Other compilers simply don’t check.

To declare a variable to be of type

, you again use the keyword

,

followed by the enumerated type name, followed by the variable list. So the statement

**Click here to view code image**

defines the two variables

 and

 to be of type

. The only

permissible values that can be assigned to these variables are the names

,

, and

.

So statements such as

and

are valid. As another example of an enumerated data type definition, the following defines the type

, with permissible values that can be assigned to a variable of this type being the

months of the year:

**Click here to view code image**

The C compiler actually treats enumeration identifiers as integer constants. Beginning with the first

name in the list, the compiler assigns sequential integer values to these names, starting with . If your

program contains these two lines:

the value  is assigned to

 (and not the name

) because it is the second

identifier listed inside the enumeration list.

If you want to have a specific integer value associated with an enumeration identifier, the integer can

be assigned to the identifier when the data type is defined. Enumeration identifiers that subsequently

appear in the list are assigned sequential integer values beginning with the specified integer value

plus 1. For example, in the definition

**Click here to view code image**

an enumerated data type

 is defined with the values

,

,

, and

. The

compiler assigns the value  to

 because it appears first in the list;  to

 because it appears

next;

 to

 because it is explicitly assigned this value; and

 to

 because it appears

immediately after

 in the list.

Program 13.1 shows a simple program using enumerated data types. The enumerated data type

 sets

 to  so that the month numbers  through

 correspond to the enumeration

values

,

, and so on. The program reads a month number and then enters a

 statement to see which month was entered. Recall that enumeration values are treated as

integer constants by the compiler, so they’re valid case values. The variable

 is assigned the

number of days in the specified month, and its value is displayed after the switch is exited. A special

test is included to see if the month is February.

```
Program 13.1 Using Enumerated Data Types
```

**Click here to view code image**

```
Program 13.1 Output
```

**Click here to view code image**

```
5
Program 13.1 Output (Rerun)
```

**Click here to view code image**

```
2
```

Enumeration identifiers can share the same value. For example, in

**Click here to view code image**

assigning either the value

 or

 to an

 variable assigns it the value ; assigning

either

 or

 assigns it the value .

Explicitly assigning an integer value to an enumerated data type variable can be done with the type

cast operator. So if

 is an integer variable that has the value , for example, the

expression

**Click here to view code image**

is permissible and assigns the value  to

.

When writing programs with enumerated data types, try not to rely on the fact that the enumerated

values are treated as integers. Instead, try to treat them as distinct data types. The enumerated data

type gives you a way to associate a symbolic name with an integer number. If you subsequently need

to change the value of that number, you must change it only in the place where the enumeration is

defined. If you make assumptions based on the actual value of the enumerated data type, you defeat

this benefit of using an enumeration.

The variations permitted when defining an enumerated data type are similar to those permitted with

structure definitions: The name of the data type can be omitted, and variables can be declared to be of

the particular enumerated data type when the type is defined. As an example showing both of these

options, the statement

**Click here to view code image**

defines an (unnamed) enumerated data type with values

,

,

, or

, and

declares a variable

 to be of that type.

Enumerated type definitions behave like structure and variable definitions as far as their scope is

concerned: Defining an enumerated data type within a block limits the scope of that definition to the

block. On the other hand, defining an enumerated data type at the beginning of the program, outside of

any function, makes the definition global to the file.

When defining an enumerated data type, you must make certain that the enumeration identifiers are

unique with respect to other variable names and enumeration identifiers defined within the same

scope.

**The **`typedef`** Statement**

C provides a capability that enables you to assign an alternate name to a data type. This is done with

a statement known as

. The statement

defines the name

 to be equivalent to the C data type

. Variables can subsequently be

declared to be of type

, as in the following statement:

The C compiler actually treats the declaration of the variables  and , shown in the preceding code,

as normal integer variables. The main advantage of the use of the

 in this case is in the

added readability that it lends to the definition of the variables. It is clear from the definition of  and

 what the intended purpose of these variables is in the program. Declaring them to be of type

 in

the traditional fashion would not have made the intended use of these variables at all clear. Of course,

choosing more meaningful variable names would have helped as well!

In many instances, a

 statement can be equivalently substituted by the appropriate

 statement. For example, you could have instead used the statement

to achieve the same results as the preceding statement. However, because the

 is handled

by the C compiler proper, and not by the preprocessor, the

 statement provides more

flexibility than does the

 when it comes to assigning names to derived data types. For

example, the following

 statement:

defines a type called

, which is an array of 81 characters. Subsequently declaring variables

to be of type

, as in

has the effect of defining the variables

 and

 to be arrays containing 81 characters.

This is equivalent to the following declaration:

**Click here to view code image**

Note that, in this case,

 could _not_ have been equivalently defined with a

preprocessor statement.

The following

 defines a type name

 to be a

 pointer:

Variables subsequently declared to be of type

, as in

are treated as character pointers by the C compiler.

To define a new type name with

, follow these steps:

**1.** Write the statement as if a variable of the desired type were being declared.

**2.** Where the name of the declared variable would normally appear, substitute the new type name.

**3.** In front of everything, place the keyword

.

As an example of this procedure, to define a type called

 to be a structure containing three

integer members called

,

, and

, you write out the structure definition, substituting

the name

 where the variable name would normally appear (before the last semicolon). Before

everything, you place the keyword

:

With this

 in place, you can subsequently declare variables to be of type

, as in

This defines

 to be an array containing 100

 structures.

When working on programs in which the source code is contained in more than one file (as described

in Chapter 14, “Working with Larger Programs”), it’s a good idea to place the common

statements into a separate file that can be included into each source file with an

statement.

As another example, suppose you’re working on a graphics package that needs to deal with drawing

lines, circles, and so on. You probably will be working very heavily with the coordinate system.

Here’s a

 statement that defines a type named

, where a

 is a structure

containing two

 members  and :

You can now proceed to develop your graphics library, taking advantage of this

 type. For

example, the declaration

**Click here to view code image**

defines

 and

 to be of type

 and sets the  and  members of

 to 0.0.

Here’s a function called

 that calculates the distance between two points.

**Click here to view code image**

As previously noted,

 is the square root function from the standard library. It is declared in the

system header file

, thus the reason for the

.

Remember, the

 statement does not actually define a new type—only a new type name. So

the

 variables  and , as defined in the beginning of this section, would in all respects be

treated as normal

 variables by the C compiler.

**Data Type Conversions**

Chapter 3, “Variables, Data Types, and Arithmetic Expressions,” briefly addressed the fact that

sometimes conversions are implicitly made by the system when expressions are evaluated. The case

you examined was with the data types

 and

. You saw how an operation that involved a

 and an

 was carried out as a floating-point operation, the integer data item being

automatically converted to floating point.

You have also seen how the type cast operator can be used to explicitly dictate a conversion. So in

the statement

the value of the variable

 is converted to type

 before the operation is performed,

thereby guaranteeing that the division will be carried out as a floating-point operation.

The C compiler adheres to strict rules when it comes to evaluating expressions that consist of

different data types.

The following summarizes the order in which conversions take place in the evaluation of two

operands in an expression:

**1.** If either operand is of type

, the other is converted to

, and

that is the type of the result.

**2.** If either operand is of type

, the other is converted to

, and that is the type of

the result.

**3.** If either operand is of type

, the other is converted to

, and that is the type of the

result.

**4.** If either operand is of type

,

,

,

, or of an enumerated

data type, it is converted to

.

**5.** If either operand is of type

, the other is converted to

,

and that is the type of the result.

**6.** If either operand is of type

, the other is converted to

, and that is the

type of the result.

**7.** If this step is reached, both operands are of type

, and that is the type of the result.

This is actually a simplified version of the steps that are involved in converting operands in an

expression. The rules get more complicated when unsigned operands are involved. For the complete

set of rules, refer to Appendix A, “C Language Summary.”

Realize from this series of steps that whenever you reach a step that says “that is the type of the

result,” you’re done with the conversion process.

As an example of how to follow these steps, see how the following expression would be evaluated,

where  is defined to be a

,  an

,  a

, and  a

 variable:

Consider first the multiplication of  by , which is the multiplication of a

 by an

. From

step 3, you find that, because  is of type

, the other operand, , is also converted to type

, and that is the type of the result of the multiplication.

Next, the division of  by  occurs, which is the division of a

 by a

. Step 4

tells you that the

 is promoted to an

. Continuing, you find from step 6 that because

one of the operands () is a

, the other operand is converted to a

, which is

also the type of the result. This division, therefore, produces a value of type

, with any

fractional part resulting from the division truncated.

Finally, step 3 indicates that if one of the operands in an expression is of type

 (as is the result

of multiplying  * ), the other operand is converted to type

, which is the type of the result.

Therefore, after the division of  by  has been performed, the result of the operation is converted to

type

 and then added into the product of  and . The final result of the preceding expression

is, therefore, a value of type

.

Remember, the type cast operator can always be used to explicitly force conversions and thereby

control the way that a particular expression is evaluated.

So, if you didn’t want the result of dividing  by  to be truncated in the preceding expression

evaluation, you could have type cast one of the operands to type

, thereby forcing the

evaluation to be performed as a floating-point division:

In this expression,  would be converted to

 before the division operation was performed,

because the type

 has higher precedence than the division operator. Because one

of the operands of the division would then be of type

, the other () would be automatically

converted to type

, and that would be the type of the result.

**Sign Extension**

Whenever a

 or

 is converted into an integer of a larger size,

the sign is extended to the left when the conversion is performed. This ensures that a

having a value of `−`, for example, will also have the value `−` when converted to a

.

Whenever an unsigned integer is converted to an integer of a larger size, as you would expect, no sign

extension occurs.

On some systems, characters are treated as signed quantities. This means that when a character is

converted to an integer, sign extension occurs. As long as characters are used from the standard

ASCII character set, this fact will never pose a problem. However, if a character value is used that is

not part of the standard character set, its sign might be extended when converted to an integer. For

example on a Mac, the character constant

 is converted to the value `−` because its value is

negative when treated as a signed, eight-bit quantity.

Recall that the C language permits character variables to be declared

, thus avoiding this

potential problem. That is, an

 variable will never have its sign extended when

converted to an integer; its value will always be greater than or equal to . For the typical eight-bit

character, a signed character variable, therefore, has the range of values from `−`

 to

,

inclusive. An unsigned character variable can range in value from  to

, inclusive.

If you want to force sign extension on your character variables, you can declare such variables to be

of type

. This ensures that sign extension will occur when the character value is

converted to an integer, even on machines that don’t do so by default.

**Argument Conversion**

You have used prototype declarations for all the functions that you have written in this book. In

Chapter 7, “Working with Functions,” you learned this was prudent because you can physically locate

the function either before or after its call, or even in another source file, with a prototype declaration.

It was also noted that the compiler automatically converts your arguments to the appropriate types as

long as it knows the types of arguments the function expects. The only way it can know this is by

having previously encountered the actual function definition or a prototype declaration.

Recall that, if the compiler sees neither the function definition nor a prototype declaration before it

encounters a call to a function, it assumes the function returns an

. The compiler also makes

assumptions about its argument types. In the absence of information about the argument types to a

function, the compiler automatically converts

,

, or

 arguments to

s and

converts

 arguments to

.

For example, assume that the compiler encounters in your program

Having not previously seen the definition of the

 function, and with no prototype

declaration for it either, the compiler generates code to convert the value stored inside the

variable  to

 and passes the result to the function. The compiler also assumes the function

returns an

.

If the

 function is defined inside another source file like this:

**Click here to view code image**

you’re in trouble. First, the function returns a

, yet the compiler thinks it returns an

.

Second, the function expects to see a

 argument, but you know the compiler will pass a

.

Remember, the bottom line here is that you should always include prototype declarations for the

functions you use. This prevents the compiler from making mistaken assumptions about return types

and argument types.

Now that you have learned more about data types, it’s time to learn about how to work with programs

that can be split into multiple source files. Chapter 14 covers this topic in detail. Before you start that

chapter, try the following exercises to make certain you understand the concepts you just learned.

**Exercises**

**1.** Define a type

 (using

) that represents a pointer to a function that

returns an

 and that takes no arguments. Refer to Chapter 10, “Pointers,” for the details on

how to declare a variable of this type.

**2.** Write a function called

 that takes as its argument a value of type

 (as defined in this chapter) and returns a pointer to a character string containing the

name of the month. In this way, you can display the value of an

 variable with a

statement such as:

**Click here to view code image**

**3.** Given the following variable declarations:

and the seven steps outlined in this chapter for conversion of operands in expressions,

determine the type and value of the following expressions:

## 14. Working with Larger Programs

The programs that have been illustrated throughout this book have all been very small and relatively

simple. Unfortunately, the programs that you will have to develop to solve your particular problems

will probably be neither as small nor as simple. Learning the proper techniques for dealing with such

programs is the topic of this chapter. As you will see, C provides all the features necessary for the

efficient development of large programs. In addition, developing with an Integrated Development

Environment (IDE) or using one of several utility programs—which are briefly mentioned in this

chapter—can make working with large projects easier.

This chapter covers a number of topics that are specific to whichever operating system and

development environment you use, but the concepts are good to learn in case you find yourself using

different development environments. Some of the topics covered include:

 Breaking larger programs into multiple files

 Compiling several files into one executable

 Working with external variables

 Extending the use of header files

 Improving your programs with utilities

**Dividing Your Program into Multiple Files**

In every program that you’ve seen so far, it was assumed that the entire program was entered into a

single file—presumably via some text editor that came with your C compiler, or a stand-alone

product such as

,

, or some Windows-based editor—and then compiled and executed. In

this single file, all the functions that the program used were included—except, of course, for the

system functions, such as

 and

. Standard header files such as

and

 were also included for definitions and function declarations. This approach

works fine when dealing with small programs—that is, programs that contain up to 100 statements or

so. However, when you start dealing with larger programs, this approach no longer suffices. As the

number of statements in the program increases, so does the time it takes to edit the program and to

subsequently recompile it. Not only that, large programming applications frequently require the

efforts of more than one programmer. Having everyone work on the same source file, or even on their

own copy of the same source file, is unmanageable.

C supports the notion of modular programming in that it does not require that all the statements for a

particular program be contained in a single file. This means that you can enter your code for a

particular module into one file, for another module into a different file, and so on. Here, the term

_module_ refers either to a single function or to a number of related functions that you choose to group

logically.

If you’re working with a windows-based project management tool, such as Metrowerks’

CodeWarrior, Code::Blocks, Microsoft Visual Studio, Apple’s Xcode, or other IDEs, working with

multiple source files is easy. You simply have to identify the particular files that belong to the project

on which you are working, and the software handles the rest for you. The next section describes how

to work with multiple files if you’re not using such a tool. That is, the next section assumes you are

compiling programs from the command line by directly issuing

 or

 commands, for example.

**Compiling Multiple Source Files from the Command Line**

Suppose you have conceptually divided your program into three modules and have entered the

statements for the first module into a file called

, the statements for the second module into a

file called

, and the statements for your

 routine into the file

. To tell the

system that these three modules actually belong to the same program, you simply include the names of

all three files when you enter the command to compile the program. For example, using

, the

command

**Click here to view code image**

```
gcc mod1.c mod2.c main.c –o dbtest
```

has the effect of separately compiling the code contained in

,

, and

. Errors

discovered in

,

, and

 are separately identified by the compiler. For

example, if the

 compiler gives output that looks like this:

**Click here to view code image**

then the compiler indicates that

 has an error at line 10, which is in the function

.

Because no messages are displayed for

 and

, no errors are found compiling those

modules.

Typically, if there are errors discovered in a module, you have to edit the module to correct the

mistakes.1 In this case, because an error was discovered only inside

, you have to edit only

this file to fix the mistake. You can then tell the C compiler to recompile your modules after the

correction has been made:

1. _The error might be due to a problem with a header file included by that module, for example, which means the header file_

_and not the module would have to be edited._

**Click here to view code image**

```
gcc mod1.c mod2.c main.c –o dbtest
```

Because no error message was reported, the executable was placed in the file

.

Normally, the compiler generates intermediate object files for each source file that it compiles. The

compiler places the resulting object code from compiling

 into the file

 by default.

(Most Windows compilers work similarly, only they might place the resulting object code into

files instead of

 files.) Typically, these intermediate object files are automatically deleted after the

compilation process ends. Some C compilers (and, historically, the standard Unix C compiler) keep

these object files around and do not delete them when you compile more than one file at a time. This

fact can be used to your advantage for recompiling a program after making a change to only one or

several of your modules. So in the previous example, because

 and

 had no

compiler errors, the corresponding

 files—

 and

—would still be around after

the

 command completed. Replacing the  from the filename

 with an  tells the C

compiler to use the object file that was produced the last time

 was compiled. So, the

following command line could be used with a compiler (in this case,

) that does not delete the

object code files:

**Click here to view code image**

```
cc mod1.o mod2.c main.o –o dbtest
```

So, not only do you not have to reedit

 and

 if no errors are discovered by the

compiler, but you also don’t have to recompile them.

If your compiler automatically deletes the intermediate

 files, you can still take advantage of

performing incremental compilations by compiling each module separately and using the

command-line option. This option tells the compiler not to link your file (that is, not to try to produce

an executable) and to retain the intermediate object file that it creates. So, typing

```
gcc –c mod2.c
```

compiles the file

 placing the resulting executable in the file

.

So, in general, you can use the following sequence to compile your three-module program

using the incremental compilation technique:

**Click here to view code image**

```
gcc –c mod1.c
Compile mod1.c => mod1.o
gcc –c mod2.c
Compile mod2.c => mod2.o
gcc –c main.c
Compile main.c => main.o
gcc mod1.o mod2.o mod3.o –o dbtest
```

The three modules are compiled separately. The previous output shows no errors were detected by

the compiler. If any were, the file could be edited and incrementally recompiled. The last line that

reads

```
gcc mod1.o mod2.o mod3.o
```

lists only object files and no source files. In this case, the object files are just linked together to

produce the executable output file

.

If you extend the preceding examples to programs that consist of many modules, you can see how this

mechanism of separate compilations can enable you to develop large programs more efficiently. For

example, the commands

**Click here to view code image**

```
gcc –c legal.c
Compile legal.c, placing output in legal.o
gcc legal.o makemove.o exec.o enumerator.o evaluator.o display.o –o superchess
```

could be used to compile a program consisting of six modules, in which only the module

needs to be recompiled.

As you’ll see in the last section of this chapter, the process of incremental compilation can be

automated by using a tool called

. The IDE tools that were mentioned at the beginning of this

chapter invariably have this knowledge of what needs recompilation, and they only recompile files as

necessary.

**Communication Between Modules**

Several methods can be used so that the modules contained in separate files can effectively

communicate. If a function from one file needs to call a function contained inside another file, the

function call can be made in the normal fashion, and arguments can be passed and returned in the

usual way. Of course, in the file that calls the function, you should _always make certain to include a_

_prototype declaration so the compiler knows the function’s argument types and the type of the_

_return value._ As noted in Chapter 13, “Extending Data Types with the Enumerated Data Type, Type

Definitions, and Data Type Conversions,” in the absence of any information about a function, the

compiler assumes it returns an

 and converts

 or

 arguments to

s and

arguments to

s when the function is called.

It’s important to remember that even though more than one module might be specified to the compiler

at the same time on the command line, _the compiler compiles each module independently_. That

means that no knowledge about structure definitions, function return types, or function argument types

is shared across module compilations by the compiler. It’s totally up to you to ensure that the

compiler has sufficient information about such things to correctly compile each module.

**External Variables**

Functions contained in separate files can communicate through _external variables_, which are

effectively an extension to the concept of the global variable discussed in Chapter 7, “Working with

Functions.”

An external variable is one whose value can be accessed and changed by another module. Inside the

module that wants to access the external variable, the variable is declared in the normal fashion and

the keyword

 is placed before the declaration. This signals to the system that a globally

defined variable from another file is to be accessed.

Suppose you want to define an

 variable called

, whose value you want to access

and possibly modify from within a function contained in another file. In Chapter 7, you learned that if

you wrote the statement

at the beginning of your program, _outside_ of any function, then its value could be referenced by any

function within that program. In such a case,

 was defined as a global variable.

Actually, this same definition of the variable

 also makes its value accessible by

functions contained in other files. Specifically, the preceding statement defines the variable

 not just as a global variable, but also as an _external_ global variable. To reference the

value of an external global variable from another module, you must declare the variable to be

accessed, preceding the declaration with the keyword

, as follows:

The value of

 can now be accessed and modified by the module in which the preceding

declaration appears. Other modules can also access the value of

 by incorporating a

similar

 declaration in the file.

You must obey an important rule when working with external variables. The variable has to be

_defined_ in some place among your source files. This is done in one of two ways. The first way is to

declare the variable outside of any function, _not_ preceded by the keyword

, as follows:

Here, an initial value can be optionally assigned to the variable, as was shown previously.

The second way to define an external variable is to declare the variable outside of any function,

placing the keyword

 in front of the declaration, and _explicitly assigning an initial value to_

_it_, as follows:

Note that these two ways are mutually exclusive.

When dealing with external variables, the keyword

 can only be omitted in one spot

throughout your source files. If you don’t omit the keyword in any one spot, in exactly one place, you

must assign the variable an initial value.

Take a look at a small program example to illustrate the use of external variables. Suppose you type

the following code into a file called

:

**Click here to view code image**

The definition of the global variable  in the preceding program makes its value accessible by any

module that uses an appropriate

 declaration. Suppose you now type the following

statements into a file called

:

Compiling the two modules

 and

 together with a command like

```
gcc main.c foo.c
```

and subsequently executing the program produces the following output at the terminal:

This output verifies that the function

 is able to access and change the value of the external

variable .

Because the value of the external variable  is referenced _inside_ the function

, you could have

placed the

 declaration of  inside the function itself, as follows:

If many functions in the file

 need to access the value of , it is easier to make the

declaration just once at the front of the file. However, if only one function or a small number of

functions need to access this variable, there is something to be said for making separate

declarations in each such function: It makes the program more organized and isolates the use of the

particular variable to those functions that actually use it.

When declaring an external array, it is not necessary to give its size. Thus, the declaration

enables you to reference a character array

 that is defined elsewhere. As with formal parameter

arrays, if the external array is multidimensional, all but the first dimension must be specified. Thus,

the declaration

suffices to declare a two-dimensional external array

 that contains 50 columns.

`Static`** Versus **`Extern`** Variables and Functions**

You now know that any variable defined outside of a function is not only a global variable, but is also

an external variable. Many situations arise in which you want to define a variable to be global but _not_

external. In other words, you want to define a global variable to be local to a particular module (file).

It makes sense to want to define a variable this way if no functions other than those contained inside a

particular file need access to the particular variable. This can be accomplished in C by defining the

variable to be

.

The statement

if made outside of any function, makes the value of

 accessible from any subsequent

point in the file in which the definition appears, _but not from functions contained in other files_.

If you need to define a global variable whose value does not have to be accessed from another file,

declare the variable to be

. This is a cleaner approach to programming: The

declaration more accurately reflects the variable’s usage and no conflicts can be created by two

modules that unknowingly both use different external global variables of the same name.

As mentioned earlier in this chapter, you can directly call a function defined in another file. Unlike

variables, no special mechanisms are required; that is, to call a function contained in another file, you

don’t need an

 declaration for that function.

When a function is _defined_, it can be declared to be

 or

, the former case being the

default. A static function can be called only from within the same file as the function appears. So, if

you have a function called

, placing the keyword

 before the function header

declaration for this function makes it callable only from within the file in which it is defined:

**Click here to view code image**

The definition of the

 function effectively becomes local to the file in which it is

defined. It cannot be called from outside the file.

The same motivations previously cited for using static variables also apply to the case of static

functions.

Figure 14.1 summarizes communication between different modules. Here two modules are depicted,

 and

.

Figure 14.1 Communication between modules.

 defines two functions:

 and

. The way things are set up here,

 calls

, which in turn calls

. This last function is defined in the

module

.

Because

 is declared

, it can only be called from within

, and by no

other module.

 defines two global variables:  and

, both of type

.  can be accessed by

any module that is linked together with

. On the other hand, the keyword

 in front of

the definition of

 means that it can only be accessed by functions defined inside

(namely

 and

).

When execution begins, the

 routine calls

. This function assigns the value

 to the global variable  and then calls the function

. Because

 is defined

in another source file (inside

), and because it doesn’t return an

,

properly includes an appropriate declaration at the beginning of the function.

The

 function returns as its value the square of the value of the global variable . Because

 wants to access the value of this variable, which is defined in another source file (in

), an appropriate

 declaration appears in

 (and, in this case, it makes no

difference whether the declaration occurs inside or outside the

 function).

The value that is returned by

 is assigned to the global variable

 inside

, which then returns back to

. Inside

, the value of the global

variable

 is displayed. This example, when run, produces a result of 4.0 at the terminal

(because that’s obviously the square of 2.0).

Study the example until you feel comfortable with it. This small—albeit impractical—example

illustrates very important concepts about communicating between modules, and it’s necessary that you

understand these concepts to work effectively with larger programs.

**Using Header Files Effectively**

In Chapter 12, “The Preprocessor,” you were introduced to the concept of the include file. As stated

there, you can group all your commonly used definitions inside such a file and then simply include the

file in any program that needs to use those definitions. Nowhere is the usefulness of the

facility greater than in developing programs that have been divided into separate program modules.

If more than one programmer is working on developing a particular program, include files provide a

means of standardization: Each programmer is using the same definitions, which have the same

values. Furthermore, each programmer is thus spared the time-consuming and error-prone task of

typing these definitions into each file that must use them. These last two points are made even stronger

when you start placing common structure definitions, external variable declarations,

definitions, and function prototype declarations into include files. Various modules of a large

programming system invariably deal with common data structures. By centralizing the definition of

these data structures into one or more include files, you eliminate the error that is caused by two

modules that use different definitions for the same data structure. Furthermore, if a change has to be

made to the definition of a particular data structure, it can be done in one place only—inside the

include file.

Recall your

 structure from Chapter 8, “Working with Structures;” following is an include file

that might be similar to one you would set up if you have to work with a lot of dates within different

modules: It is also a good example of how to tie together many of the concepts you’ve learned up to

this point.

**Click here to view code image**

The header file defines two enumerated data types,

 and

 and the date structure (and

note the use of the enumerated data types); uses

 to create a type called

; and declares

functions that use this type, a macro to set a date to specific values (using compound literals), and an

external variable called

, that will presumably be set to today’s date (and is defined in

one of the source files).

As an example using this header file, the following is a rewritten version of the

function from Chapter 8.

**Click here to view code image**

**Other Utilities for Working with Larger Programs**

As briefly mentioned previously, the IDE can be a powerful tool for working with larger programs. If

you still want to work from the command line, there are tools you might want to learn how to use.

These tools are not part of the C language. However, they can help speed your development time,

which is what it’s all about.

Following is a list of tools you might want to consider when working with larger programs. If you are

running Unix, you will find a plethora of commands at your disposal that can also help you in your

development efforts. This is just the tip of the iceberg here. Learning how to write programs in a

scripting language, such as the Unix shell, can also prove useful when dealing with large numbers of

files.

**The **`make`** Utility**

This powerful utility (or its GNU version

) allows you to specify a list of files and their

dependencies in a special file known as a Makefile. The

 program automatically recompiles

files only when necessary. This is based on the modification times of a file. So, if

 finds that

your source (

) file is newer than your corresponding object (

) file, it automatically issues the

commands to recompile the source file to create a new object file. You can even specify source files

that depend on header files. For example, you can specify that a module called

 is

dependent on its source file

 as well as the header file

. Then, if you change

anything inside the

 header file, the

 utility automatically recompiles the

 file. This is based on the simple fact that the header file is newer than the source

file.

Following is a simple Makefile that you could use for the three-module example from this chapter. It

is assumed here that you’ve placed this file in the same directory as your source files.

**Click here to view code image**

```
cat Makefile
```

A detailed explanation of how this Makefile works is not provided here. In a nutshell, it defines the

set of source files (SRC), the corresponding set of object files (OBJ), the name of the executable

(PROG), and some dependencies. The first dependency,

says that the executable is dependent on the object files. So, if one or more object files change, the

executable needs to be rebuilt. The way to do that is specified on the following

 command line,

which must be typed with a leading tab, as follows:

The last line of the Makefile,

says that each object file depends on its corresponding source file. So, if a source file changes, its

corresponding object file must be rebuilt. The

 utility has built-in rules that tell it how to do

that.

Here’s what happens the first time you run

:

**Click here to view code image**

```
make
```

That’s kind of nice!

 compiled each individual source file and then linked the resulting object

files to create the executable.

If you instead had an error in

, here’s what the output from

 would have looked like:

**Click here to view code image**

```
make
```

Here,

 found there was an error in compiling

 and stopped the

 process, which is

its default action.

If you correct

 and run

 again, here’s what happens:

**Click here to view code image**

```
make
```

Notice that

 didn’t recompile

. That’s because it knew it didn’t have to. Therein lies

the real power and elegance of the

 utility.

Even with this simple example, you can use the sample Makefile to start using

 for your own

programs. Appendix E, “Resources,” tells you where you can turn for more information on this

powerful utility.

**The **`cvs`** Utility**

This is one of several utilities for managing source code. It provides for automatic version-tracking of

source code, and keeps track of changes that are made to a module. This allows you to re-create a

particular version of a program if needed (either to roll back code or to re-create an older version for

customer support, for example). With

 (which stands for Concurrent Versions System), you

“check out” a program (using the

 command with the checkout option), make your changes to it,

and then “check it back in” (using the

 command with the

 option). This mechanism

avoids the potential conflict that can arise if more than one programmer wants to edit the same source

file. With

, programmers can be at multiple locations and can all work on the same source code

over a network.

**Unix Utilities: **`ar`**, **`grep`**, **`sed`**, and so on**

A wide assortment of commands available under Unix makes large program development easier and

more productive. For example, you can use

 to create your own library. This is useful, for

example, if you create a bunch of utility functions that you frequently use or want to share. Just as you

linked your program with the

 option whenever you used a routine from the standard math library,

so too can you specify your own library at link time, using the option

`lib`. During the link edit

phase, the library is automatically searched to locate functions that you reference from the library.

Any such functions are pulled from the library and linked together with your program.

Other commands such as

 and

 are useful for searching for strings in a file or making global

changes to a set of files. For example, combined with a little shell programming skills, you can easily

use

 to change all occurrences of one particular variable name to another across a set of source

files. The

 command simply searches a file or files for a specified string. This is useful for

locating a variable or function in a set of source files, or a macro in a set of header files, for example.

So the command

```
grep todaysDate main.c
```

can be used to search the file

 for all lines containing the string

. The

command

**Click here to view code image**

```
grep –n todaysDate *.c *.h
```

searches all source and header files in the current directory and displays each match preceded by its

relative line number within the file (the use of the

 option). You have seen how the C language

supports division of your program into smaller modules and incremental and independent compilation

of those modules. Header files provide the “glue” between your modules when you use them to

specify shared prototype declarations, macros, structure definitions, enumerations, and so on.

If you are using an IDE, managing multiple modules in a program is straightforward. The IDE

application keeps track of the files that need to be recompiled when you make changes. If you’re

instead using a command-line compiler, like

, you either have to keep track of the files that need

to be recompiled yourself, or you should resort to a tool such as

 to automatically keep track for

you. If you are compiling from the command line, you’ll want to look into other tools that can help you

search your source files, make global changes to them, and create and maintain program libraries.

## 15. Input and Output Operations in C

All reading and writing of data up to this point has been done through your output window, otherwise

known as the console or terminal. When you wanted to input some information, you either used the

 or

 functions. All program results were displayed in your window with a

call to the

 function.

The C language itself does not have any special statements for performing input/output (I/O)

operations; all I/O operations in C must be carried out through function calls. These functions are

contained in the standard C library. This chapter covers some additional input and output functions as

well as how to work with files. Topics covered include

 Covering basic I/O with

 and

 Maximizing

 and

 with flags and modifiers

 Redirecting input and output from files

 Using file functions and pointers. Recall the use of the following

 statement from

previous programs that used the

 or

 function:

This include file contains function declarations and macro definitions associated with the I/O routines

from the standard library. Therefore, whenever using a function from this library, you should include

this file in your program.

In this chapter, you learn about many of the I/O functions that are provided in the standard library.

Unfortunately, space does not permit lengthy details about these functions or discussions of each

function that is offered. Refer to Appendix B, “The Standard C Library,” for a list of most of the

functions in the library.

**Character I/O: **`getchar()`** and **`putchar()`

The

 function proved convenient when you wanted to read data a single character at a

time. You saw how you could develop a function called

 to read an entire line of text

that the user inputted. This function repeatedly called

 until a newline character was

read.

There is an analogous function for writing data a single character at a time. The name of this function

is

.

A call to the

 function is quite simple: The only argument it takes is the character to be

displayed. So, the call

in which  is defined as type

, has the effect of displaying the character contained in .

The call

has the effect of displaying the newline character, which, as you know, causes the cursor to move to

the beginning of the next line.

**Formatted I/O: **`printf()`** and **`scanf()`

You have been using the

 and

 functions throughout this book. In this section,

you learn about all of the options that are available for formatting data with these functions.

The first argument to both

 and

 is a character pointer. This points to the format

string. The format string specifies how the remaining arguments to the function are to be displayed in

the case of

, and how the data that is read is to be interpreted in the case of

.

**The **`printf()`** Function**

You have seen in various program examples how you could place certain characters between the

character and the specific so-called conversion character to more precisely control the formatting of

the output. For example, you saw in Program 4.3A how an integer value before the conversion

character could be used to specify a _field width_. The format characters

 specified the display of

an integer value right-justified in a field width of two columns. You also saw in exercise 6 in Chapter

4, “Program Looping,” how a minus sign could be used to left-justify a value in a field.

The general format of a

 conversion specification is as follows:

**Click here to view code image**

Optional fields are enclosed in brackets and must appear in the order shown.

Tables 15.1, 15.2, and 15.3 summarize all possible characters and values that can be placed directly

after the  sign and before the

 specification inside a format string.

**Table 15.1**

**Flags**

**Table 15.2**

**Width and Precision Modifiers**

**Table 15.3**

**Type Modifiers**

Table 15.4 lists the conversion characters that can be specified in the format string.

**Table 15.4**

**Conversion Characters**

Tables 15.1 to 15.4 might appear a bit overwhelming. As you can see, many different combinations

can be used to precisely control the format of your output. The best way to become familiar with the

various possibilities is through experimentation. Just make certain that the number of arguments you

give to the

 function matches the number of  signs in the format string (with

 as the

exception, of course). And, in the case of using an  in place of an integer for the field width or

precision modifiers, remember that

 is expecting an argument for each asterisk as well.

Program 15.1 shows some of the formatting possibilities using

.

```
Program 15.1 Illustrating the
 Formats
```

**Click here to view code image**

```
Program 15.1 Output
```

**Click here to view code image**

It’s worthwhile to take some time to explain the output in detail. The first set of output deals with the

display of integers:

,

,

, and “normal”

s. The first line displays  in

decimal (

), octal (

), hexadecimal (

), and unsigned (

) formats. Notice that octal numbers

are not preceded by a leading  when they are displayed.

The next line of output displays the value of  again. First,  is displayed in hexadecimal notation

using

. The use of a capital  (

) causes

 to use uppercase letters A–F instead of

lowercase letters when displaying numbers in hexadecimal. The  modifier (

) causes a leading

 to appear before the number and causes a leading

 to appear when the capital  is used as the

conversion character (

).

The fourth

 call first uses the  flag to force a sign to appear, even if the value is positive

(normally, no sign is displayed). Then, the space modifier is used to force a leading space in front of

a positive value. (Sometimes this is useful for aligning data that might be positive or negative; the

positive values have a leading space; the negative ones have a minus sign.) Next,

 is used to

display the value of  right-justified within a field width of seven characters. The  flag specifies

zero fill. Therefore, four leading zeroes are placed in front of the value of , which is

. The final

conversion in this call,

 is used to display the value of  using a minimum of seven digits. The

net effect is the same as specifying

: Four leading zeroes are displayed, followed by the three-

digit number

.

The fifth

 call displays the value of the

 variable  in various formats. Any

integer format can be specified to display the value of a

.

The next

 call shows what happens when

 is used to display the value of an

. Because the value assigned to  is larger than the maximum positive value that

can be stored in a

 on the machine on which this program was run, it is displayed as a

negative number when the

 format characters are used.

The next-to-last

 call in this set shows how the  modifier is used to display

integers, and the final

 call in the set shows how

 integers can be displayed.

The second set of output illustrates various formatting possibilities for displaying

s and

s. The first output line of this set shows the result of displaying a

 value using

,

, and

 formats. As mentioned, unless specified otherwise, the

 and

 formats default to six

decimal places. With the

 format,

 decides whether to display the value in either

 or

 format, depending upon the magnitude of the value and on the specified precision. If the exponent

is less than −4 or greater than the optionally specified precision (remember, the default is 6),

 is

used; otherwise,

 is used. In either case, trailing zeroes are automatically removed, and a decimal

point is displayed only if nonzero digits follow it. In general,

 is the best format to use for

displaying floating-point numbers in the most aesthetically pleasing format.

In the next line of output, the precision modifier

 is specified to limit the display of  to two

decimal places. As you can see,

 is nice enough to automatically round the value of  for

you. The line that immediately follows shows the use of the

 precision modifier to suppress the

display of any decimal places, including the decimal point, in the

 format. Once again, the value of

 is automatically rounded.

The modifiers

, as used for generating the next line of output, specify that the value is to be

displayed in a minimum of seven columns, to two decimal places of accuracy. Because both values

need fewer than seven columns to be displayed,

 right-justifies the value (adding spaces

on the left) within the specified field width.

In the next three lines of output, the value of the

 variable  is displayed with various

formats. The same format characters are used for the display of

s and

 values,

because, as you’ll once again recall,

s are automatically converted to

s when passed

as arguments to functions. The

 call

specifies that the value of  is to be displayed to three decimal places. The asterisk after the period in

the format specification instructs

 to take the next argument to the function as the value of

the precision. In this case, the next argument is . This value could also have been specified by a

variable, as in

**Click here to view code image**

which makes this feature useful for dynamically changing the format of a display.

The final line of the

s and

s set shows the result of using the format characters

 for displaying the value of . In this case, both the field width and the precision are given as

arguments to the function, as indicated by the two asterisks in the format string. Because the first

argument after the format string is 8, this is taken as the field width. The next argument, 2, is taken as

the precision. The value of  is, therefore, displayed to two decimal places in a field size of eight

characters. Notice that the minus sign as well as the decimal point are included in the field-width

count. This is true for any field specifier.

In the next set of program output, the character , which was initially set to the character , is

displayed in various formats. The first time it is displayed using the familiar

 format characters.

On the next line, it is displayed twice with a field-width specification of 3. This results in the display

of the character with two leading spaces.

A character can be displayed using any integer format specification. In the next line of output, the

value of  is displayed in hexadecimal. The output indicates that on this machine the character  is

internally represented by the number hexadecimal 58.

In the final set of program output, the character string  is displayed. The first time it is displayed

with the normal

 format characters. Then, a precision specification of 5 is used to display just the

first five characters from the string. This results in the display of the first five letters of the alphabet.

In the third output line from this set, the entire character string is once again displayed, this time using

a field-width specification of 30. As you can see, the string is displayed right-justified in the field.

The final two lines from this set show five characters from the string  being displayed in a field-

width size of 20. The first time, these five characters are displayed right-justified in the field. The

second time, the minus sign results in the display of the first five letters left-justified in the field. The

vertical bar character was printed to verify that the format characters

 actually result in the

display of 20 characters at the terminal (five letters followed by 15 spaces).

The

 characters are used to display the value of a pointer. Here, you are displaying the integer

pointer

 and the character pointer

. You should note that you will probably get different values

displayed on your system because your pointers will most likely contain different addresses.

The format of the output when using

 is implementation-defined, but in this example, the pointers

are displayed in hexadecimal format. According to the output, the pointer variable

 contained the

address bffffc20 hexadecimal, and the pointer

 contained the address bffffbf0.

The final set of output shows the use of the

 format characters. In this case, the corresponding

argument to

 must be of type pointer to

, unless a type modifier of ,

, , ,

, ,

, or  is specified.

 actually stores the number of characters it has written so far into the

integer pointed to by this argument. So, the first occurrence of

 causes

 to store the value

 inside the integer variable

 because that’s how many characters have been written so far by this

call. The second occurrence of

 causes the value

 to be stored inside

. This is because 12

characters had been displayed at that point by

. Notice that inclusion of the

 inside the

format string has no effect on the actual output produced by

.

**The **`scanf()`** Function**

Like the

 function, many more formatting options can be specified inside the format string

of a

 call than have been illustrated up to this point. As with

,

 takes

optional modifiers between the  and the conversion character. These optional modifiers are

summarized in Table 15.5. The possible conversion characters that can be specified are summarized

in Table 15.6.

**Table 15.5**

**Conversion Modifiers**

**Table 15.6**

**Conversion Characters**

When the

 function searches the input stream for a value to be read, it always bypasses any

leading so-called _whitespace_ characters, where _whitespace_ refers to either a blank space, horizontal

tab (

), vertical tab (

), carriage return (

), newline (

), or form-feed character

(

). The exceptions are in the case of the

 format characters—in which case the next character

from the input, no matter what it is, is read—and in the case of the bracketed character string read—in

which case, the characters contained in the brackets (or _not_ contained in the brackets) specify the

permissible characters of the string.

When

 reads in a particular value, reading of the value terminates as soon as the number of

characters specified by the field width is reached (if supplied) or until a character that is not valid for

the value being read is encountered. In the case of integers, valid characters are an optionally signed

sequence of digits that are valid for the base of the integer that is being read (decimal: 0–9, octal: 0–

7, hexadecimal: 0–9, a–f, or A–F). For

s, permissible characters are an optionally signed

sequence of decimal digits, followed by an optional decimal point and another sequence of decimal

digits, all of which can be followed by the letter  (or ) and an optionally signed exponent. In the

case of

, a hexadecimal floating value can be supplied in the format of a leading

, followed by a

sequence of hexadecimal digits with an optional decimal point, followed by an optional exponent

preceded by the letter  (or ).

For character strings read with the

 format, any nonwhitespace character is valid. In the case of

format, all characters are valid. Finally, in the case of the bracketed string read, valid characters are

only those enclosed within the brackets (or not enclosed within the brackets if the  character is used

after the open bracket).

Recall from Chapter 8, “Working with Structures,” when you wrote the programs that prompted the

user to enter the time from the terminal, any nonformat characters that were specified in the format

string of the

 call were expected on the input. So, for example, the

 call

**Click here to view code image**

means that three integer values are to be read in and stored in the variables

,

, and

, respectively. Inside the format string, the  character specifies that colons are expected as

separators between the three integer values.

To specify that a percent sign is expected as input, double percent signs are included in the format

string, as follows:

Whitespace characters inside a format string match an arbitrary number of whitespace characters on

the input. So, the call

with the line of text

assigns the value

 to  and a space character to  because this is the character that appears

immediately after the characters

 on the input. If the following

 call is made instead:

and the same line of text is entered, the value

 is assigned to  and the character

 to  because

the blank space in the format string causes the

 function to ignore any leading whitespace

characters after the characters

 have been read.

Table 15.5 indicates that an asterisk can be used to skip fields. If the

 call

**Click here to view code image**

is executed and the following line of text is typed in:

**Click here to view code image**

the value

 is stored in

; the five characters

 are stored in the character array

; the

floating value

 is matched but not assigned; and the character string

 is stored in

, terminated by a

. The next call to

_picks up where the last one left off_. So,

a subsequent call such as

**Click here to view code image**

has the effect of storing the character string

 in

 and the string

 in

, and causes the function to wait for an integer value to be typed.

Remember that

 expects pointers to the variables where the values that are read in are to be

stored. You know from Chapter 10, “Pointers,” why this is necessary—so that

 can make

changes to the variables; that is, store the values that it reads into them. Remember also that to specify

a pointer to an array, only the name of the array needs be specified. So, if

 is defined as an

appropriately sized array of characters, the

 call

reads the next 80 characters from the input and stores them in

.

The

 call

indicates that the string to be read can consist of any character except for a slash. Using the preceding

call on the following line of text

has the effect of storing the string

 in

 because the string is not

terminated until the  is matched (which is also the character read by

 on the next call).

To read an entire line from the terminal into the character array

, you can specify that the newline

character at the end of the line is your string terminator:

The newline character is repeated outside the brackets so that

 matches it and does not read

it the next time it’s called. (Remember,

 always continues reading from the character that

terminated its last call.)

When a value is read that does not match a value expected by

 (for example, typing in the

character  when an integer is expected),

 does not read any further items from the input

and immediately returns. Because the function returns the number of items that were successfully read

and assigned to variables in your program, this value can be tested to determine if any errors

occurred on the input. For example, the call

**Click here to view code image**

tests to make certain that

 successfully read and assigned three values. If not, an

appropriate message is displayed.

Remember, the return value from

 indicates the number of values read _and assigned_, so the

call

returns 2 when successful and not 3 because you are reading and assigning _two_ integers (skipping one

in between). Note also that the use of

 (to obtain the number of characters read so far) does not get

included in the value returned by

.

Experiment with the various formatting options provided by the

 function. As with the

 function, a good understanding of these various formats can be obtained only by trying

them in actual program examples.

**Input and Output Operations with Files**

So far, when a call was made to the

 function by one of the programs in this book, the data

that was requested by the call was always read in from keyboard input by your program’s user.

Similarly, all calls to the

 function resulted in the display of the desired information to

your active window. To improve the utility of your programs, you need to be able to read data from,

and write data to, files, which are covered in this section.

**Redirecting I/O to a File**

Both read and write file operations can be easily performed under many operating systems, including

Windows, Linux, and Unix, without anything special being done at all to the program. Type Program

15.2, a very simple example that takes a number, then performs some very simple calculations on it.

```
Program 15.2 A Simple Example
```

**Click here to view code image**

Simple enough, but suppose you want to keep the results in a file. If you want to write the results from

this program into a file called

, for example, all that you need to do under Unix or

Windows if running from a command prompt is to redirect the output from the program into the file

 by executing the program with the following command:

This command instructs the system to execute the program

 but to redirect the output

normally written to the command prompt into a file called results.txt instead. So, any values displayed

by

 do not appear in your window but are instead written into the file called

.

While program 15.2 is interesting, it would be even more valuable to prompt the user to enter a

number and then perform the calculations on the number and display the results. Program 15.3 shows

that slightly tweaked program.

```
Program 15.3 A Simple, yet More Interactive, Example
```

**Click here to view code image**

Now suppose you want to save the data from this program to a file, called

. You

would type the following line at your command prompt:

This time, it may look as though the program is hung up and not responding. This is partially true. The

program is not advancing because it is waiting for input from the user—looking for the user to enter a

number to perform the calculations on. This is the downside to directing output to a file in this

manner. All output goes into the file, even the

 statement used to prompt the user for data

entry. If you examine the contents of

, you would get the following, assuming you

entered 6.5 as your number.

**Click here to view code image**

This verifies that the output from the program went into the file

 as described

previously. You might want to try running the program with different filenames and different numbers

to see that it works repeatedly.

You can do a similar type of redirection for the input to your programs. Any call to a function that

normally reads data from your window, such as

 and

, can be easily made to

read its information from a file. Create a file with just a single number in it (for this example, the

filename is

, and contains simply the number 4), and then run program1503 again, but

use the following command line:

The following output appears at the terminal after this command is entered:

**Click here to view code image**

Notice that the program requested that a number be entered but did not wait for you to type in a

number. This is because the input to program1503—but not its output—was redirected from the file

called

. Therefore, the

 call from the program had the effect of reading the

value from the file

 and not from your command prompt. The information must be

entered in the file the same way that it would be typed in. The

 function itself does not

actually know (or care) whether its input is coming from your window or from a file; all it cares

about is that it is properly formatted.

Naturally,  you can redirect the input and the output to a program at the same time. The command

**Click here to view code image**

causes execution of the program contained in program1503 to read all program input from the file

 and to write all program results into the file

.

The method of redirecting the program’s input and/or its output is often practical. For example,

suppose you are writing an article for a magazine and have typed the text into a file called

.

Program 9.8 counted the number of words that appeared in lines of text entered at the terminal. You

could use this very same program to count the number of words in your article simply by typing in the

following command1:

1. _Unix systems provide a_`wc`_command, which can also count words. Also, recall that this program was designed to work on_

_text files, not word processing files, such as MS Word .doc files._

Of course, you have to remember to include an extra carriage return at the end of the

 file

because your program was designed to recognize an end-of-data condition by the presence of a single

newline character on a line.

Note that I/O redirection, as described here, is not actually part of the ANSI definition of C. This

means that you might find operating systems that don’t support it. Luckily, most do.

**End of File**

The preceding point about end of data is worthy of more discussion. When dealing with files, this

condition is called _end of file_. An end-of-file condition exists when the final piece of data has been

read from a file. Attempting to read past the end of the file might cause the program to terminate with

an error, or it might cause the program to go into an infinite loop if this condition is not checked by the

program. Luckily, most of the functions from the standard I/O library return a special flag to indicate

when a program has reached the end of a file. The value of this flag is equal to a special name called

, which is defined in the standard I/O include file

.

As an example of the use of the

 test in combination with the

 function, Program

15.4 reads in characters and echoes them back in the terminal window until an end of file is reached.

Notice the expression contained inside the

 loop. As you can see, an assignment does not have

to be made in a separate statement.

```
Program 15.4 Copying Characters from Standard Input to Standard Output
```

**Click here to view code image**

If you compile and execute Program 15.4, redirecting the input to a file with a command such as

the program displays the contents of the file

 at the terminal. Try it and see! Actually, the

program serves the same basic function as the

 command under Unix, and you can use it to

display the contents of any text file you choose.

In the

 loop of Program 15.4, the character that is returned by the

 function is

assigned to the variable  and is then compared against the defined value

. If the values are

equal, this means that you have read the final character from the file. One important point must be

mentioned with respect to the

 value that is returned by the

 function: The function

actually returns an

 and not a

. This is because the

 value must be unique; that is, it

cannot be equal to the value of any character that would normally be returned by

.

Therefore, the value returned by

 is assigned to an

 and not a

 variable in the

preceding program. This works out okay because C allows you to store characters inside

s, even

though, in general, it might not be the best of programming practices.

If you store the result of the

 function inside a

 variable, the results are

unpredictable. On systems that do sign extension of characters, the code might still work okay. On

systems that don’t do sign extension, you might end up in an infinite loop.

The bottom line is to always remember to store the result of

 inside an

 so that you

can properly detect an end-of-file condition.

The fact that you can make an assignment inside the conditional expression of the

 loop

illustrates the flexibility that C provides in the formation of expressions. The parentheses are required

around the assignment because the assignment operator has lower precedence than the not equals

operator.

**Special Functions for Working with Files**

It is very likely that many of the programs you will develop will be able to perform all their I/O

operations using just the

,

,

, and

 functions and the

notion of I/O redirection. However, situations do arise when you need more flexibility to work with

files. For example, you might need to read data from two or more different files or to write output

results into several different files. To handle these situations, special functions have been designed

expressly for working with files. Several of these functions are described in the following sections.

**The **`fopen`** Function**

Before you can begin to do any I/O operations on a file, the file must first be _opened_. To open a file,

you must specify the name of the file. The system then checks to make certain that this file actually

exists and, in certain instances, creates the file for you if it does not. When a file is opened, you must

also specify to the system the type of I/O operations that you intend to perform with the file. If the file

is to be used to read in data, you normally open the file in _read mode_. If you want to write data into

the file, you open the file in _write mode_. Finally, if you want to append information to the end of a file

that already contains some data, you open the file in _append mode_. In the latter two cases, write and

append mode, if the specified file does not exist on the system, the system creates the file for you. In

the case of read mode, if the file does not exist, an error occurs.

Because a program can have many different files open at the same time, you need a way to identify a

particular file in your program when you want to perform some I/O operation on the file. This is done

by means of a _file pointer_.

The function called

 in the standard library serves the function of opening a file on the

system and of returning a unique file pointer with which to subsequently identify the file. The function

takes two arguments: The first is a character string specifying the name of the file to be opened; the

second is also a character string that indicates the mode in which the file is to be opened. The

function returns a file pointer that is used by other library functions to identify the particular file.

If the file cannot be opened for some reason, the function returns the value

, which is defined

inside the header file

.2 Also defined in this file is the definition of a type called

.

To store the result returned by the

 function in your program, you must define a variable of

type “pointer to

.”

2. _NULL is “officially” defined in the header file_

_; however, it is most likely also defined in_

.

If you take the preceding comments into account, the statements

**Click here to view code image**

have the effect of opening a file called

 in read mode. (Write mode is specified by the string

, and append mode is specified by the string

.) The

 call returns an identifier for

the opened file that is assigned to the

 pointer variable

. Subsequent testing of this

variable against the defined value

, as in the following:

**Click here to view code image**

tells you whether the open was successful.

You should always check the result of an

 call to make certain it succeeds. Using a

pointer can produce unpredictable results.

Frequently, in the

 call, the assignment of the returned

 pointer variable and the test

against the

 pointer are combined into a single statement, as follows:

**Click here to view code image**

The

 function also supports three other types of modes, called _update_ modes (

,

, and

). All three update modes permit both reading and writing operations to be

performed on a file. Read update (

) opens an existing file for both reading and writing. Write

update (

) is like write mode (if the file already exists, the contents are destroyed; if one doesn’t

exist, it’s created), but once again both reading and writing are permitted. Append update (

)

opens an existing file or creates a new one if one doesn’t exist. Read operations can occur anywhere

in the file, but write operations can only add data to the end.

Under operating systems such as Windows, which distinguish text files from binary files, a  must be

added to the end of the mode string to read or write a binary file. If you forget to do this, you will get

strange results, even though your program will still run. This is because on these systems, carriage

return/line feed character pairs are converted to return characters when they are read from or written

to text files. Furthermore, on input, a file that contains a Ctrl+Z character causes an end-of-file

condition if the file was not opened as a binary file. So,

**Click here to view code image**

opens the binary file

 for reading.

**The **`getc()`** and **`putc()`** Functions**

The function

 enables you to read in a single character from a file. This function behaves

identically to the

 function described previously. The only difference is that

takes an argument: a

 pointer that identifies the file from which the character is to be read. So, if

 is called as shown previously, then subsequent execution of the statement

has the effect of reading a single character from the file

. Subsequent characters can be read

from the file simply by making additional calls to the

 function.

The

 function returns the value

 when the end of file is reached, and as with the

 function, the value returned by

 should be stored in a variable of type

.

As you might have guessed, the

 function is equivalent to the

 function, only it

takes two arguments instead of one. The first argument to

 is the character that is to be

written into the file. The second argument is the

 pointer. So the call

writes a newline character into the file identified by the

 pointer

. Of course, the

identified file must have been previously opened in either write or append mode (or in any of the

update modes) for this call to succeed.

**The **`fclose()`** Function**

One operation that you can perform on a file, which must be mentioned, is that of closing the file. The

 function, in a sense, does the opposite of what the

 does: It tells the system that

you no longer need to access the file. When a file is closed, the system performs some necessary

housekeeping chores (such as writing all the data that it might be keeping in a buffer in memory to the

file) and then dissociates the particular file identifier from the file. After a file has been closed, it can

no longer be read from or written to unless it is reopened.

When you have completed your operations on a file, it is a good habit to close the file. When a

program terminates normally, the system automatically closes any open files for you. It is generally

better programming practice to close a file as soon as you are done with it. This can be beneficial if

your program has to deal with a large number of files, as there are practical limits on the number of

files that can be kept simultaneously open by a program. Your system might have various limits on the

number of files that you can have open simultaneously. This might only be an issue if you are working

with multiple files in your program.

By the way, the argument to the

 function is the

 pointer of the file to be closed. So,

the call

closes the file associated with the

 pointer

.

With the functions

,

,

, and

, you can now proceed to write a

program that will copy one file to another. Program 15.5 prompts the user for the name of the file to

be copied and the name of the resultant copied file. This program is based upon Program 15.4. You

might want to refer to that program for comparison purposes.

Assume that the following three lines of text have been previously typed into the file

:

**Click here to view code image**

```
Program 15.5 Copying Files
```

**Click here to view code image**

```
Program 15.5 Output
```

**Click here to view code image**

```
copyme
here
```

Now examine the contents of the file

. The file should contain the same three lines of text as

contained in the

 file.

The

 function call in the beginning of the program is given a field-width count of 63 just to

ensure that you don’t overflow your

 or

 character arrays. The program then opens

the specified input file for reading and the specified output file for writing. If the output file already

exists and is opened in write mode, its previous contents are overwritten on most systems.

If either of the two

 calls is unsuccessful, the program displays an appropriate message at

the terminal and proceeds no further, returning a nonzero exit status to indicate the failure. Otherwise,

if both opens succeed, the file is copied one character at a time by means of successive

 and

 calls until the end of the file is encountered. The program then closes the two files and

returns a zero exit status to indicate success.

**The **`feof`** Function**

To test for an  end-of-file condition on a file, the function

 is provided. The single argument

to the function is a

 pointer. The function returns an integer value that is nonzero if an attempt

has been made to read past the end of a file, and is zero otherwise. So, the statements

**Click here to view code image**

have the effect of displaying the message “Ran out of data” at the terminal if an end-of-file condition

exists on the file identified by

.

Remember,

 tells you that an attempt has been made to read past the end of the file, which is

not the same as telling you that you just read the last data item from a file. You have to read one past

the last data item for

 to return nonzero.

**The **`fprintf()`** and **`fscanf()`** Functions**

The functions

 and

 are provided to perform the analogous operations of the

 and

 functions on a file. These functions take an additional argument, which is

the

 pointer that identifies the file to which the data is to be written or from which the data is to

be read. So, to write the character string

 into the file

identified by

, you can write the following statement:

**Click here to view code image**

Similarly, to read in the next floating-point value from the file identified by

 into the variable

, the statement

can be used. As with

,

 returns the number of arguments that are successfully

read and assigned or the value

, if the end of the file is reached before any of the conversion

specifications have been processed.

**The **`fgets()`** and **`fputs()`** Functions**

For reading and writing entire lines of data from and to a file, the

 and

 functions

can be used. The

 function is called as follows:

```
buffer
n
filePtr
```

`buffer` is a pointer to a character array where the line that is read in will be stored; `n` is an integer

value that represents the maximum number of characters to be stored into `buffer`; and `filePtr`

identifies the file from which the line is to be read.

The

 function reads characters from the specified file until a newline character has been

read (which _will_ get stored in the buffer) or until _n-1_ characters have been read, whichever occurs

first. The function automatically places a null character after the last character in `buffer`. It returns

the value of `buffer` (the first argument) if the read is successful, and the value

 if an error

occurs on the read or if an attempt is made to read past the end of the file.

The

 function can be combined with

 (see Appendix B, “The Standard C

Library”) to perform line-oriented reading in a more orderly and controlled fashion than by using

 alone.

The

 function writes a line of characters to a specified file. The function is called as

follows:

```
buffer
filePtr
```

Characters stored in the array pointed to by `buffer` are written to the file identified by `filePtr`

until the null character is reached. The terminating null character is _not_ written to the file.

There are also analogous functions called

 and

 that can be used to read a line from

the terminal and write a line to the terminal, respectively. These functions are described in Appendix

B.

`stdin`**, **`stdout`**, and **`stderr`

When a C program is executed, three files are automatically opened by the system for use by the

program. These files are identified by the _constant_

 pointers

,

, and

,

which are defined in

. The

 pointer

 identifies the standard input of the

program and is normally associated with your terminal window. All standard I/O functions that

perform input and do not take a

 pointer as an argument get their input from

. For

example, the

 function reads its input from

, and a call to this function is equivalent

to a call to the

 function with

 as the first argument. So, the call

reads in the next integer value from the standard input, which is normally your terminal window. If the

input to your program has been redirected to a file, this call reads the next integer value from the file

to which the standard input has been redirected.

As you might have guessed,

 refers to the standard output, which is normally also associated

with your terminal window. So, a call such as

can be replaced by an equivalent call to the

 function with

 as the first

argument:

**Click here to view code image**

The

 pointer

 identifies the standard error file. This is where most of the error

messages produced by the system are written and is also normally associated with your terminal

window. The reason

 exists is so that error messages can be logged to a device or file other

than where the normal output is written. This is particularly desirable when the program’s output is

redirected to a file. In such a case, the normal output is written into the file, but any system error

messages still appear in your window. You might want to write your own error messages to

for this same reason. As an example, the

 call in the following statement:

**Click here to view code image**

writes the indicated error message to

 if the file

 cannot be opened for reading. In

addition, if the standard output has been redirected to a file, this message still appears in your

window.

**The **`exit()`** Function**

At times, you might want to force the termination of a program, such as when an error condition is

detected by a program. You know that program execution is automatically terminated whenever the

last statement in

 is executed or when executing a

 from

. To explicitly

terminate a program, no matter from what point you are executing, the

 function can be

called. The function call

```
n
```

has the effect of terminating (exiting from) the current program. Any open files are automatically

closed by the system. The integer value `n` is called the _exit status_, and has the same meaning as the

value returned from

.

The standard header file

 defines

 as an integer value that you can

use to indicate the program has failed and

 to be one that you can use to indicate it

has succeeded.

When a program terminates simply by executing the last statement in

, its exit status is

undefined. If another program needs to use this exit status, you mustn’t let this happen. In such a case,

make certain that you exit or return from

 with a defined exit status.

As an example of the use of the

 function, the following function causes the program to

terminate with an exit status of

 if the file specified as its argument cannot be

opened for reading. Naturally, you might want to return the fact that the open failed instead of taking

such a drastic action by terminating the program.

**Click here to view code image**

Remember that there’s no real difference between exiting or returning from

. They both

terminate the program, sending back an exit status. The main difference between

 and

 is when they’re executed from inside a function other than

. The

 call

terminates the program _immediately_ whereas

 simply transfers control back to the calling

routine.

**Renaming and Removing Files**

The

 function from the library can be used to change the name of a file. It takes two

arguments: the old filename and the new filename. If for some reason the renaming operation fails (for

example, if the first file doesn’t exist, or the system doesn’t allow you to rename the particular file),

 returns a nonzero value. The code

**Click here to view code image**

renames the file called

 to

 and checks the result of the operation to ensure it

succeeded.

The

 function deletes the file specified by its argument. It returns a nonzero value if the

file removal fails. The code

**Click here to view code image**

attempts to remove the file

 and writes an error message to standard error and exit if the

removal fails.

Incidentally, you might be interested in using the

 function to report errors from standard

library routines. For more details, consult Appendix B.

This concludes our discussion of I/O operations under C. As mentioned, not all of the library

functions are covered here due to lack of space. The standard C library contains a wide selection of

functions for performing operations with character strings, for _random_ I/O, mathematical

calculations, and dynamic memory management. Appendix B lists many of the functions inside this

library.

**Exercises**

**1.** Type in and run the three programs presented in this chapter. Compare the output produced by

each program with the output presented in the text.

**2.** Go back to programs developed earlier in this book and experiment with redirecting their input

and output to files.

**3.** Write a program to copy one file to another, replacing all lowercase characters with their

uppercase equivalents.

**4.** Write a program that merges lines alternately from two files and writes the results to

.

If one file has fewer lines than the other, the remaining lines from the larger file should simply

be copied to

.

**5.** Write a program that writes columns _m_ through _n_ of each line of a file to

. Have the

program accept the values of _m_ and _n_ from the terminal window.

**6.** Write a program that displays the contents of a file at the terminal 20 lines at a time. At the end

of each 20 lines, have the program wait for a character to be entered from the terminal. If the

character is the letter , the program should stop the display of the file; any other character

should cause the next 20 lines from the file to be displayed.

## 16. Miscellaneous and Advanced Features

This chapter discusses some miscellaneous features of the C language that have not yet been covered

and provides a discussion of some more advanced topics, such as command-line arguments and

dynamic memory allocation. The topics presented in this chapter are varied, but they are important to

know as you will see many of these concepts in C programs you encounter. Topics covered include

 Understanding the

 statement, and why you should avoid it

 Maximizing space by using unions

 Adding the null statement to your programs

 Implementing statements that include the comma operator

 Using command-line arguments with your programs

 Dynamically allocating memory with

 and

, and cleaning it up with

**Miscellaneous Language Statements**

This section discusses two statements you haven’t encountered to this point: the

 and the _null_

statements.

**The **`goto`** Statement**

Anyone who has learned about structured programming knows of the bad reputation afforded to the

 statement. Virtually every computer language has such a statement.

Execution of a

 statement causes a direct branch to be made to a specified point in the program.

This branch is made immediately and unconditionally upon execution of the

. To identify where

in the program the branch is to be made, a _label_ is needed. A label is a name that is formed with the

same rules as variable names and must be immediately followed by a colon. The label is placed

directly before the statement to which the branch is to be made and must appear in the same function

as the

.

So, for example, the statement

causes the program to branch immediately to the statement that is preceded by the label

. This label can be located anywhere in the function, before or after the

, and

might be used as shown:

**Click here to view code image**

Programmers who are lazy frequently abuse the

 statement to branch to other portions of their

code. The

 statement interrupts the normal sequential flow of a program. As a result, programs

are harder to follow. Using many

s in a program can make it impossible to decipher. This style

of programming is often derisively referred to as “spaghetti code.” For this reason,

 statements

are not considered part of good programming style.

**The null Statement**

C permits a solitary semicolon to be placed wherever a normal program statement can appear. The

effect of such a statement, known as the _null_ statement, is that nothing is done. Although this might

seem useless, it is often used by C programmers in

,

, and

 loops. For example, the

purpose of the following statement is to store all the characters read in from the standard input into

the character array pointed to by

 until a newline character is encountered.

**Click here to view code image**

All of the operations are performed inside the looping-conditions part of the

 statement. The

null statement is needed because the compiler takes the statement that follows the looping expression

as the body of the loop. Without the null statement, whatever statement that follows in the program is

treated as the body of the program loop by the compiler.

The following

 statement copies characters from the standard input to the standard output until the

end of file is encountered:

**Click here to view code image**

The next

 statement counts the number of characters that appear in the standard input:

**Click here to view code image**

As a final example illustrating the null statement, the following loop copies the character string

pointed to by

 to the one pointed to by

.

The reader is advised that there is a tendency among certain programmers to try to squeeze as much as

possible into the condition part of the

 or into the condition or looping part of the

. Try not

to become one of those programmers. In general, only those expressions involved with testing the

condition of a loop should be included inside the condition part. Everything else should form the body

of the loop. The only case to be made for forming such complex expressions might be one of

execution efficiency. Unless execution speed is that critical, you should avoid using these types of

expressions.

The preceding

 statement is easier to read when written like this:

**Working with Unions**

One of the more unusual constructs in the C programming language is the _union_. This construct is used

mainly in more advanced programming applications in which it is necessary to store different types of

data in the same storage area. For example, if you want to define a single variable called , which

could be used to store a single character, a floating-point number, or an integer, you could first define

a union called, perhaps,

:

The declaration for a union is identical to that of a structure, except the keyword

 is used

where the keyword

 is otherwise specified. The real difference between structures and

unions has to do with the way memory is allocated. Declaring a variable to be of type

, as in

does _not_ define  to contain three distinct members called , , and ; rather, it defines  to contain a

_single_ member that is called _either_ , , or . In this way, the variable  can be used to store either a

 or a

 or an

, but not all three (or not even two of the three). You can store a

character in the variable  with the following statement:

The character stored in  can subsequently be retrieved in the same manner. So, to display its value at

the terminal, for example, the following could be used:

To store a floating-point value in , the notation

 is used:

Finally, to store the result of dividing an integer

 by 2 in , the following statement can be

used:

Because the

,

, and

 members of  all exist in the same place in memory, only one

value can be stored in  at a time. Furthermore, it is your responsibility to ensure that the value

retrieved from a union is consistent with the way it was last stored in the union.

A union member follows the same rules of arithmetic as the type of the member that is used in the

expression. So in

the expression is evaluated according to the rules of integer arithmetic because

 and  are both

integers.

A union can be defined to contain as many members as desired. The C compiler ensures that enough

storage is allocated to accommodate the largest member of the union. Structures can be defined that

contain unions, as can arrays. When defining a union, the name of the union is not required, and

variables can be declared at the same time that the union is defined. Pointers to unions can also be

declared, and their syntax and rules for performing operations are the same as for structures.

One of the members of a union variable can be initialized. If no member name is specified, the _first_

member of the union is set to the specified value, as in:

This sets the first member of , which is , to the character .

By specifying the member name, any member of the union can be initialized like so:

This sets the floating member  of the union mixed variable  to the value

.

An automatic union variable can also be initialized to another union variable of the same type:

Here, the function

 assigns to the automatic union variable  the value of the argument .

The use of a union enables you to define arrays that can be used to store elements of different data

types. For example, the statement

**Click here to view code image**

sets up an array called

, consisting of

 elements. Each element of the array

contains a structure consisting of a character pointer called

, an enumeration member called

, and a union member called

. Each

 member of the array can contain either an

,

a

, or a

. The member

 might be used to keep track of the type of value stored in

the member

. For example, you could assign it the value

 if it contained an

,

 if it contained a

, and

 if it contained a

. This information

would enable you to know how to reference the particular

 member of a particular array

element.

To store the character

 in

, and subsequently set the

 field to indicate that a

character is stored in that location, the following two statements could be used:

When sequencing through the elements of

, you could determine the type of data value stored

in each element by setting up an appropriate series of test statements. For example, the following loop

would display each name and its associated value from

 at the terminal:

**Click here to view code image**

The type of application illustrated might be practical for storage of a symbol table, for example,

which might contain the name of each symbol, its type, and its value (and perhaps other information

about the symbol as well).

**The Comma Operator**

At first glance, you might not realize that a comma can be used in expressions as an operator. The

comma operator is at the bottom of the precedence totem pole, so to speak. In Chapter 4, “Program

Looping,” you learned that inside a

 statement you could include more than one expression in any

of the fields by separating each expression with a comma. For example, the

 statement that begins

**Click here to view code image**

initializes the value of  to  _and_  to

 before the loop begins, and increments the value of  _and_

subtracts 10 from the value of  each time after the body of the loop is executed.

The comma operator can be used to separate multiple expressions anywhere that a valid C expression

can be used. The expressions are evaluated from left to right. So, in the statement

the value of

 is added into

 and then  is incremented. Note that you don’t need braces

here because just one statement follows the

 statement. (It consists of two expressions

separated by the comma operator.)

Because all operators in C produce a value, the value of the comma operator is that of the rightmost

expression.

Note that a comma, used to separate arguments in a function call, or variable names in a list of

declarations, for example, is a separate syntactic entity and is _not_ an example of the use of the comma

operator.

**Type Qualifiers**

The following qualifiers can be used in front of variables to give the compiler more information

about the intended use of the variable and, in some cases, to help it generate better code.

**The **`register`** Qualifier**

If a function uses a particular variable heavily, you can request that access to the variable be made as

fast as possible by the compiler. Typically, this means requesting that it be stored in one of the

machine’s registers when the function is executed. This is done by prefixing the declaration of the

variable by the keyword

, as follows:

Both local variables and formal parameters can be declared as

 variables. The types of

variables that can be assigned to registers vary among machines. The basic data types can usually be

assigned to registers, as well as pointers to any data type.

Even if your compiler enables you to declare a variable as a

 variable, it is still not

guaranteed that it will do anything with that declaration. It is up to the compiler.

You might want to also note that you cannot apply the address operator to a

 variable.

Other than that,

 variables behave just as ordinary automatic variables.

**The **`volatile`** Qualifier**

The

 qualifier is sort of the inverse to

. It tells the compiler explicitly that the

specified variable _will_ change its value. It’s included in the language to prevent the compiler from

optimizing away seemingly redundant assignments to a variable, or repeated examination of a

variable without its value seemingly changing. A good example is to consider an I/O port. Suppose

you have an output port that’s pointed to by a variable in your program called

. If you want

to write two characters to the port, for example an O followed by an N, you might have the following

code:

A smart compiler might notice two successive assignments to the same location and, because

 isn’t being modified in between, simply remove the first assignment from the program. To

prevent this from happening, you declare

 to be a

 pointer, as follows:

**The **`restrict`** Qualifier**

Like the

 qualifier,

 is an optimization hint for the compiler. As such, the

compiler can choose to ignore it. It is used to tell the compiler that a particular pointer is the only

reference (either indirect or direct) to the value it points to throughout its scope. That is, the same

value is not referenced by any other pointer or variable within that scope.

The lines

tell the compiler that, for the duration of the scope in which

 and

 are defined,

they will never access the same value. Their use for pointing to integers inside an array, for example,

is mutually exclusive.

**Command-line Arguments**

Many times, a program is developed that requires the user to enter a small amount of information at

the terminal. This information might consist of a number indicating the triangular number that you

want to have calculated or a word that you want to have looked up in a dictionary.

Rather than having the program request this type of information from the user, you can supply the

information to the program at the time the program is executed. This capability is provided by what is

known as _command-line arguments_.

As pointed out previously, the only distinguishing quality of the function

 is that its name is

special; it specifies where program execution is to begin. In fact, the function

 is actually

_called_ upon at the start of program execution by the C system (known more formally as the _runtime_

system), just as you call a function from within your own C program. When

 completes

execution, control is returned to the runtime system, which then knows that your program has

completed execution.

When

 is called by the runtime system, two arguments are actually passed to the function.

The first argument, which is called

 by convention (for _arg_ument _c_ount), is an integer value that

specifies the number of arguments typed on the command line. The second argument to

 is an

array of character pointers, which is called

 by convention (for _arg_ument _v_ector). There are

 + 1 character pointers contained in this array, where

 always has a minimum value of .

The first entry in this array is a pointer to the name of the program that is executing or is a pointer to a

null string if the program name is not available on your system. Subsequent entries in the array point

to the values that were specified in the same line as the command that initiated execution of the

program. The last pointer in the

 array,

, is defined to be null.

To access the command-line arguments, the

 function must be appropriately declared as

taking two arguments. The conventional declaration that is used appears as follows:

**Click here to view code image**

Remember, the declaration of

 defines an array that contains elements of type “pointer to

.” As a practical use of command-line arguments, recall Program 9.10, which looked up a word

inside a dictionary and printed its meaning. You can make use of command-line arguments so that the

word whose meaning you want to find can be specified at the same time that the program is executed,

as in the following command:

This eliminates the need for the program to prompt the user to enter a word because it is entered on

the command line.

If the previous command is executed, the system automatically passes to

 a pointer to the

character string

 in

. Recall that

 contains a pointer to the name of the

program, which in this case is

.

The

 routine might appear as follows:

**Click here to view code image**

The

 routine tests to make certain that a word was typed after the program name when the

program was executed. If it wasn’t, or if more than one word was typed, the value of

 is not

equal to 2. In this case, the program writes an error message to standard error and terminates,

returning an exit status of

.

If

 is equal to 2, the

 function is called to find the word pointed to by

 in the

dictionary. If the word is found, its definition is displayed.

As another example of command-line arguments, Program 15.3 was a file-copy program. Program

16.1, which follows, takes the two filenames from the command line rather than prompting the user to

type them in.

```
Program 16.1 File Copy Program Using Command-line Arguments
```

**Click here to view code image**

The program first checks to make certain that two arguments were typed after the program name. If so,

the name of the input file is pointed to by

, and the name of the output file by

.

After opening the first file for reading and the second file for writing, and after checking both opens to

make certain they succeeded, the program copies the file character by character as before.

Note that there are four different ways for the program to terminate: incorrect number of command-

line arguments, can’t open the file to be copied for reading, can’t open the output file for writing, and

successful termination. Remember, if you’re going to use the exit status, you should _always_ terminate

the program with one. If your program terminates by falling through the bottom of

, it returns

an _undefined_ exit status.

If Program 16.1 were called

 and the program was executed with the following command line:

then the

 array would look like Figure 16.1 when

 is entered.

Figure 16.1

 array on startup of

.

Remember that command-line arguments are _always_ stored as character strings. Execution of the

program

 with the command-line arguments 2 and 16, as in

stores a pointer to the character string

 inside

, and a pointer to the string

 inside

. If the arguments are to be interpreted as numbers by the program (as you might suspect is

the case in the

 program), they must be converted by the program itself. Several routines are

available in the program library for doing such conversions, such as

,

,

,

, and

. These are described in Appendix B, “The Standard C

Library.”

**Dynamic Memory Allocation**

Whenever you define a variable in C—whether it is a simple data type, an array, or a structure—you

are effectively reserving one or more locations in the computer’s memory to contain the values that

will be stored in that variable. The C compiler automatically allocates the correct amount of storage

for you.

It is frequently desirable, if not necessary, to be able to _dynamically_ allocate storage while a program

is running. Suppose you have a program that is designed to read in a set of data from a file into an

array in memory. Suppose, however, that you don’t know how much data is in the file until the

program starts execution. You have three choices:

 Define the array to contain the maximum number of possible elements at compile time.

 Use a variable-length array to dimension the size of the array at runtime.

 Allocate the array dynamically using one of C’s memory allocation routines.

Using the first approach, you have to define your array to contain the maximum number of elements

that would be read into the array, as in the following:

**Click here to view code image**

Now, as long as the data file contains 1,000 elements or less, you’re in business. But if the number of

elements exceeds this amount, you must go back to the program, change the value of

, and recompile it. Of course, no matter what value you select, you always have the

chance of running into the same problem again in the future.

With the second approach, if you can determine the number of elements you need before you start

reading in the data (perhaps from the size of the file, for example), you can then define a variable-

length array as follows:

**Click here to view code image**

Here, it is assumed that the variable

 contains the aforementioned number of data items

to read in.

Using the dynamic memory allocation functions, you can get storage as you need it. That is, this

approach enables you to allocate memory as the program is executing. To use dynamic memory

allocation, you must first learn about three functions and one new operator.

**The **`calloc()`** and **`malloc()`** Functions**

In the standard C library, two functions, called

 and

, can be used to allocate

memory at runtime. The

 function takes two arguments that specify the number of elements

to be reserved and the size of each element in _bytes_. The function returns a pointer to the beginning of

the allocated storage area in memory. The storage area is also automatically set to 0.

The

 function returns a pointer to

, which is C’s generic pointer type. Before storing

this returned pointer inside a pointer variable in your program, it can be converted into a pointer of

the appropriate type using the type cast operator.

The

 function works similarly, except that it only takes a single argument—the total

number of bytes of storage to allocate—and also doesn’t automatically set the storage area to 0.

The dynamic memory allocation functions are declared in the standard header file

,

which should be included in your program whenever you want to use these routines.

**The **`sizeof`** Operator**

To determine the size of data elements to be reserved by

 or

 in a machine-

independent way, the C

 operator should be used. The

 operator returns the size of

the specified item in bytes. The argument to the

 operator can be a variable, an array name,

the name of a basic data type, the name of a derived data type, or an expression. For example, writing

gives the number of bytes needed to store an integer. On a Pentium 4 machine, this has the value

because an integer occupies 32 bits on that machine. If  is defined to be an array of 100 integers, the

expression

gives the amount of storage required for the 100 integers of  (or the value

 on a Pentium 4). The

expression

has as its value the amount of storage required to store one

 structure. Finally, if

is defined as an array of

 elements, the expression

**Click here to view code image**

gives the number of elements contained in

 (

 must be a previously defined array, and not a

formal parameter or externally referenced array). The expression

also produces the same result. The macro

**Click here to view code image**

simply generalizes this technique. It enables you to write code like

and

**Click here to view code image**

You should remember that

 is actually an operator, and not a function, even though it looks

like a function. This operator is evaluated at compile time and not at runtime, unless a variable-length

array is used in its argument. If such an array is not used, the compiler evaluates the value of the

 expression and replaces it with the result of the calculation, which is treated as a constant.

Use the

 operator wherever possible to avoid having to calculate and hard-code sizes into

your program.

Getting back to dynamic memory allocation, if you want to allocate enough storage in your program to

store 1,000 integers, you can call

 as follows:

**Click here to view code image**

Using

, the function call looks like this:

**Click here to view code image**

Remember that both

 and

 are defined to return a pointer to

 and, as

noted, this pointer should be type cast to the appropriate pointer type. In the preceding example, the

pointer is type cast to an integer pointer and then assigned to

.

If you ask for more memory than the system has available,

 (or

) returns a null

pointer. Whether you use

 or

, be certain to test the pointer that is returned to

ensure that the allocation succeeded.

The following code segment allocates space for 1,000 integer pointers and tests the pointer that is

returned. If the allocation fails, the program writes an error message to standard error and then exits.

**Click here to view code image**

If the allocation succeeds, the integer pointer variable

 can be used as if it were pointing to

an array of 1,000 integers. So, to set all 1,000 elements to −1, you could write

**Click here to view code image**

assuming  is declared to be an integer pointer.

To reserve storage for  elements of type

, you first need to define a pointer

of the appropriate type

and could then proceed to call the

 function to reserve the appropriate number of elements

**Click here to view code image**

Execution of the preceding statement proceeds as follows:

**1.** The

 function is called with two arguments, the first specifying that storage for

elements is to be dynamically allocated and the second specifying the size of each element.

**2.** The

 function returns a pointer in memory to the allocated storage area. If the

storage cannot be allocated, the null pointer is returned.

**3.** The pointer is type cast into a pointer of type “pointer to

” and is then

assigned to the pointer variable

.

Once again, the value of

 should be subsequently tested to ensure that the allocation

succeeded. If it did, its value is nonnull. This pointer can then be used in the normal fashion, as if it

were pointing to an array of

 elements. For example, if

 contains an

integer member called

, you can assign 100 to this member as pointed to by

 with

the following statement:

**The **`free`** Function**

When you have finished working with the memory that has been dynamically allocated by

 or

, you should give it back to the system by calling the

 function.

The single argument to the function is a pointer to the beginning of the allocated memory, as returned

by a

 or

 call. So, the call

returns the memory allocated by the

 call shown previously, provided that the value of

 still points to the _beginning_ of the allocated memory.

The

 function does not return a value.

The memory that is released by

 can be reused by a later call to

 or

.

For programs that need to allocate more storage space than would otherwise be available if it were

all allocated at once, this is worth remembering. Make certain you give the

 function a valid

pointer to the beginning of some previously allocated space.

Dynamic memory allocation is invaluable when dealing with linked structures, such as linked lists.

When you need to add a new entry to the list, you can dynamically allocate storage for one entry in the

list and link it into the list with the pointer returned by

 or

. For example,

assume that

 points to the end of a singly linked list of type

, defined as

follows:

Here is a function called

 that takes as its argument a pointer to the start of the linked

list and that adds a new entry to the end of the list.

**Click here to view code image**

If the allocation succeeds, a null pointer is placed in the

 member of the newly allocated linked-

list entry (pointed to by

).

The function returns a pointer to the new list entry, or the null pointer if the allocation fails (verify that

this is, in fact, what happens). If you draw a picture of a linked list and trace through the execution of

, it will help you to understand how the function works.

Another function, called

, is associated with dynamic memory allocation. It can be used

to shrink or expand the size of some previously allocated storage. For more details, consult Appendix

B.

This chapter concludes coverage of the features of the C language. In Chapter 17, “Debugging

Programs,” you learn some techniques that will help you to debug your C programs. One involves

using the preprocessor. The other involves the use of a special tool, called an interactive debugger.

**Exercises**

**1.** Type in and run the program presented in this chapter. Check the program’s results by

comparing the original file you chose to copy with the filename you entered to copy and ensure

the two are the same.

**2.** Finish the program that takes a word as a command-line argument and looks up the word to see

whether it is in the array of terms and definitions, providing the definition if it is found, or

informs the user that the term is not in the program’s glossary if it isn’t found.

## 17. Debugging Programs

This chapter teaches you two techniques you can use to debug your programs. One involves using the

preprocessor to allow for the conditional inclusion of debugging statements in your program. The

other technique involves the use of an interactive debugger. In this chapter, you are introduced to a

popular debugger called

. Even if you use a different debugger (such as

, or one built in to an

IDE tool), it is likely that your debugger will have similarities to

.

Again, as discussed in the opening of Chapter 14, “Working with Larger Programs,” some of the

topics covered in this chapter may not seem applicable to you depending on the operating system and

development environment you use, but the concepts are important and universal.

**Debugging with the Preprocessor**

As noted in Chapter 12, “The Preprocessor,” conditional compilation is useful when debugging

programs. The C preprocessor can be used to insert debugging code into your program. By

appropriate use of

 statements, the debugging code can be enabled or disabled at your

discretion. Program 17.1 is a program (admittedly contrived) that reads in three integers and prints

out their sum. Note that when the preprocessor identifier

 is defined, the debugging code

(which prints to

) is compiled with the rest of the program, and when

 isn’t defined,

the debugging code is left out.

```
Program 17.1 Adding Debug Statements with the Preprocessor
```

**Click here to view code image**

```
Program 17.1 Output
1 2 3
Program 17.1 Output (Rerun)
```

```
1 2 e
```

Note that the value displayed for  can be anything because its value was not set by the

call and it was not initialized by the program.

The statements

**Click here to view code image**

are analyzed by the preprocessor. If the identifier

 has been previously

 (

), the preprocessor sends the statements that follow up to the #

 (the two

s) to the compiler to be compiled. If

 hasn’t been defined, the two

s never make it to the compiler (they’re removed from the program by the preprocessor). As

you can see, the program prints out messages after it reads in the integers. The second time the

program is run, an invalid character is entered (). The debugging output informs you of the error.

Note that to turn off the debugging code, all you have to do is remove (or comment out) the line

and the

 statements are not compiled with the rest of the program. Although this program

is so short you might not feel it’s worth the bother, consider how easy it is to turn debugging code on

and off in a program several hundreds of lines long by simply changing one line.

You can even control the debugging from the command line when the program is compiled. If you’re

using

, the command

compiles the file

, defining the preprocessor variable

 for you. This is equivalent to

putting the following line in your program:

Take a look at a slightly longer program. Program 17.2 takes up to two command-line arguments.

Each of these is converted into an integer value and is assigned to the corresponding variables

and

. To convert the command-line arguments into integers, the standard library function

 is used. This function takes a character string as its argument and returns its corresponding

representation as an integer. The

 function is declared in the header file

,

which is included at the beginning of Program 17.2.

After processing the arguments, the program calls the

 function, passing the two

command-line values as arguments. This function simply returns the product of these two arguments.

As you can see, when the

 identifier is defined, various debugging messages are printed, and

when it isn’t defined, only the result is printed.

```
Program 17.2 Compiling in Debug Code
```

**Click here to view code image**

```
Program 17.2 Output
```

**Click here to view code image**

```
gcc –D DEBUG p18-2.c
Compile with DEBUG defined
a.out 5 10
Program 17.2 Output (Rerun)
gcc p18-2.c
Compile without DEBUG defined
a.out 2 5
```

When the program is ready for distribution, the debugging statements can be left in the source file

without affecting the executable code, as long as

 isn’t defined. If a bug is found at some later

time, the debugging code can be compiled in and the output examined to see what’s happening.

The previous method is still rather clumsy because the programs themselves tend to be difficult to

read. One thing you can do is change the way the preprocessor is used. You can define a macro that

can take a variable number of arguments to produce your debugging output:

**Click here to view code image**

and use it instead of

 as follows:

**Click here to view code image**

This gets evaluated as follows:

**Click here to view code image**

The

 macro can be used throughout a program, and the intent is quite clear, as shown in

Program 17.3.

```
Program 17.3 Defining a
 Macro
```

**Click here to view code image**

```
Program 17.3 Output
gcc pre3.c
a.out 8 12
```

As you can see, the program is much more readable in this form. When you no longer need debugging

output, simply define the macro to be nothing:

This tells the preprocessor to replace calls to the

 macro with nothing, so all uses of

simply turn into null statements.

You can expand on the notion of the

 macro a little further to allow for both compile-time and

execution-time debugging control: Declare a global variable

 that defines a debugging level.

All

 statements less than or equal to this level produce output.

 now takes at least two

arguments; the first is the level:

**Click here to view code image**

If the debugging level is set to 1 or 2, only the first

 statement produces output; if the

debugging level is set to 3 or more, both

 statements produce output. The debugging level can

be set via a command-line option at execution time as follows:

**Click here to view code image**

```
a.out –d1
Set debugging level to 1
a.out -d3
Set debugging level to 3
```

The definition for

 is straightforward:

**Click here to view code image**

So

**Click here to view code image**

becomes

**Click here to view code image**

Again, if

 is defined to be nothing, the

 calls become null statements.

The following definition provides all the mentioned features, as well as the ability to control the

definition of

 at compile time.

**Click here to view code image**

When compiling a program containing the previous definition (which you can conveniently place

inside a header file and include in your program), you either define

 or not. If you compile

 as follows:

```
gcc prog.c
```

it compiles in the null definition for

 based on the

 clause shown in the previous

preprocessor statements. On the other hand, if you compile your program like this:

```
gcc –D DEBON prog.c
```

the

 macro that calls

 based on the debug level is compiled in with the rest of your

code.

At runtime, if you have compiled in the debugging code, you can select the debug level. As noted, this

can be done with a command-line option as follows:

```
a.out –d3
```

Here, the debug level is set to 3. Presumably, you would process this command-line argument in your

program and store the debug level in a variable (probably global) called

. And in this case,

only

 macros that specify a level of 3 or greater cause the

 calls to be made.

Note that

 sets the debugging level to zero and no debugging output is generated even

though the debugging code is still in there.

To summarize, you have seen here a two-tiered debugging scheme: Debugging code can be compiled

in or out of the code, and when compiled in, different debugging levels can be set to produce varying

amounts of debugging output.

**Debugging Programs with **`gdb`

 is a powerful interactive debugger that is frequently used to debug programs compiled with

GNU’s

 compiler. It allows you to run your program, stop at a predetermined location, display

and/or set variables, and continue execution. It allows you to trace your program’s execution and even

execute it one line at a time.

 also has a facility for determining where _core dumps_ occur. A core

dump occurs due to some abnormal event, possibly division by zero or attempts to access past the end

of an array. This results in the creation of a file named core that contains a snapshot of the contents of

the process’s memory at the time it terminated.1

1. _Your system might be configured to disable the automatic creation of this_`core`_file, often due to the large size of these_

_files. Sometimes, this has to do with the maximum file creation size, which can be changed with the_`ulimit`_command._

Your C program must be compiled with the

 compiler using the

 option to make full use of

’s features. The

 option causes the C compiler to add extra information to the output file,

including variable and structure types, source filenames, and C statement to machine code mappings.

Program 17.4 shows a program that attempts to access elements past the end of an array.

```
Program 17.4 A Simple Program for Use with
```

**Click here to view code image**

Here’s what happens when the program is run on a Mac OS X system from a terminal window (on

other systems you might get a different message displayed when you run the program):

```
a.out
```

Use

 to try to track down the error. This is certainly a contrived example; nevertheless, it is

illustrative.

First, make sure you compile the program with the

 option. Then, you can start up

 on the

executable file, which is

 by default. This might result in lines of introductory messages being

displayed on your system:

**Click here to view code image**

```
gcc –g p18.4.c
Recompile with debugging information for gdb
gdb a.out
Start up gdb on the executable file
```

When

 is ready to accept commands, it displays a

 prompt. In our simple example, you’re

simply telling it to run your program by entering the

 command. This causes

 to start

execution of your program until it finishes or an abnormal event occurs:

**Click here to view code image**

```
run
```

So your program receives an error (as it did before), but it still remains under the control of

.

That’s the nice part because now you can see what it was doing when the error occurred as well as

look at the values of variables at the time of the error.

As you can see from the previous display, the program tried to perform an invalid memory access at

line 9 in your program. The actual line in question is automatically displayed from your source file.

To gain a little context around that line, you can use the

 command, which displays a window of

10 lines around the specified line (5 lines before and 4 lines after):

**Click here to view code image**

```
list 9
```

You can look at variables by using the

 command. Take a look at what the value of

 was at

the time the program stopped with an error:

```
print sum
```

This value for

 is obviously out of whack (and on your system might differ from what’s shown

here). The

 notation is used by

 to keep track of the values you’ve previously displayed, so

you can easily reference them again later.

Take a look at what the index variable  is set to:

```
print i
```

Oops! That’s not good. You have only five elements in the array and you tried to access the 233rd

element when the error occurred. On your system, the error might occur earlier or later. But

eventually, you should get an error.

Before you exit from

, look at another variable. See how nicely

 deals with variables like

arrays and structures:

**Click here to view code image**

```
print data
Show the contents of the data array
print data[0]
Show the value of the first element
```

You’ll see an example of a structure a little later. To complete this first example with

, you need

to learn how to get out. You can do that with the

 command:

**Click here to view code image**

```
quit
y
```

Even though the program had an error, technically speaking, it was still active inside

; the error

merely caused your program’s execution to be suspended, but not terminated. That’s the reason

asked for confirmation about quitting.

**Working with Variables**

 has two basic commands that allow you to work with variables in your program. One you’ve

seen already is

. The other allows you to set the value of a variable. This is done with the

 command. The

 command actually takes a number of different options, but

 is the

one you want to use to assign a value to a variable:

**Click here to view code image**

```
set var i=5
print i
set var i=i*2
You can write any valid expression
print i
set var i=$1+20
You can use so-called "convenience variables"
print i
```

A variable must be accessible by the current function, and the process must be _active_, that is, running.

 maintains an idea of a current line (like an editor), a current file (the source file of the program),

and a current function. When

 starts up without a core file, the current function is

, the

current file is the one that contains

, and the current line is the first executable line in

; otherwise, the current line, file, and procedure are set to the location where the program

aborted.

If a local variable with the specified name doesn’t exist,

 looks for an external variable of the

same name. In the previous example, the function executing at the time the invalid access occurred

was

, and  was a variable local to

.

A function can be specified as part of the variable name in the form `function`

`variable` to

reference a variable local to a specific routine, for example,

**Click here to view code image**

```
print main::i
Display contents of i in main
set var main::i=0
Set value of i in main
```

Note that attempting to set a variable in an inactive function (that is, a function that is not either

currently executing or waiting for another function to return to continue its own execution) is an error

and results in the following message:

**Click here to view code image**

Global variables can be directly referenced as `file'`

`var`. This forces

 to access an

external variable as defined in the file _file_ and ignore any local variable of the same name in the

current function.

Structure and union members can be accessed using standard C syntax. If

 is a pointer to a

,

 prints the year member of the structure pointed to

by

.

Referencing a structure or union without a member causes the contents of the entire structure or union

to be displayed.

You can force

 to display a variable in a different format, for example hexadecimal, by following

the

 command with a  and a letter that specifies the format to use. Many

 commands can

be abbreviated with a single letter. In the following example, the abbreviation for the

command, which is , is used:

**Click here to view code image**

```
set var i=35
Set i to 3
p /x i
Display i in hexadecimal
```

**Source File Display**

 provides several commands that give you access to the source files. This enables you to debug

the program without having to reference a source listing or open your source files in other windows.

As mentioned earlier,

 maintains an idea of what the current line and file are. You’ve seen how

you can display the area around the current line with the

 command, which can be abbreviated

as . Each time you subsequently type the

 command (or more simply, just press the _Enter_ or

_Return_ key), the next 10 lines from the file are displayed. This value of

 is the default and can be

set to any value by using the

 command.

If you want to display a range of lines, you can specify the starting and ending line numbers, separated

by a comma, as follows:

**Click here to view code image**

```
list 10,15
List lines 10 through 15
```

Lines from a function can be listed by specifying the function’s name to the

 command:

**Click here to view code image**

```
list foo
Display lines for function foo
```

If the function is in another source file,

 automatically switches to that file. You can find the name

of the current source file being displayed with

 by typing in the command

.

Typing a  after the

 command causes the next 10 lines from the current file to be displayed,

which is the same action that occurs if just

 is typed. Typing a  causes the previous 10 lines to

be displayed. Both the  and  options can also be followed by a number to specify a relative offset

to be added or subtracted from the current line.

**Controlling Program Execution**

Displaying lines from a file doesn’t modify the way a program is executed. You must use other

commands for that. You’ve seen two commands that control the execution of a program in

:

,

which runs the program from the beginning, and

, which terminates execution of the current

program.

The

 command can be followed by command-line arguments and/or redirection ( or ), and

 handles them properly. Subsequent use of the  command without any arguments reuses the

previous arguments and redirection. You can display the current arguments with the command

.

**Inserting Breakpoints**

The

 command can be used to set _breakpoints_ in your program. A breakpoint is just as its

name implies—a point in your program that, when reached during execution, causes the program to

“break” or pause. The program’s execution is suspended, which allows you to do things such as look

at variables and determine precisely what’s going on at the point.

A breakpoint can be set at any line in your program by simply specifying the line number to the

command. If you specify a line number but no function or filename, the breakpoint is set on that line in

the current file; if you specify a function, the breakpoint is set on the first executable line in that

function.

**Click here to view code image**

```
break 12
Set breakpoint on line 12
break main
Set breakpoint at start of main
break mod2.c:foo
Breakpoint in function foo in file mod2.c
```

When a breakpoint is reached during program execution,

 suspends execution of your program,

returns control to you, and identifies the breakpoint and the line of your program at which it stopped.

You can do anything you want at that point: You can display or set variables, set or unset breakpoints,

and so on. To resume execution of the program, you can simply use the

 command, which

can be abbreviated as simply .

**Single Stepping**

Another useful command for controlling program execution is the

 command, which can be

abbreviated as . This command single steps your program, meaning that one line of C code in your

program is executed for each

 command you enter. If you follow the

 command with a

number, then that many lines are executed. Note that a line might contain several C statements;

however,

 is line oriented, and executes all statements on a line as a single step. If a statement

spans several lines, single stepping the first line of the statement causes all the lines of the statement

to be executed. You can single step your program at any time that a

 is appropriate (after a

signal or breakpoint).

If the statement contains a function call and you

,

 takes you into the function (provided it’s

not a system library function; these are typically not entered). If you use the

 command instead

of

,

 makes the function call and does not step you into it.

Try some of

’s features on Program 17.5, which otherwise serves no useful purpose.

```
Program 17.5 Working with gdb
```

**Click here to view code image**

In the sample session for Program 17.5, your output might be slightly different, depending on which

version and on what system you are running

.

**Click here to view code image**

```
Program 17.5 gdb Session
gcc -g p18-5.c
gdb a.out
list main
break main
Set breakpoint in main
run
Start program execution
step
Execute line 20
print today
print array
This array hasn't been initialized yet
step
Run another line
print array
Now try it
That's better
list 23,28
step 5
Execute 5 lines
print string
print string[1]
print array[i]
The program set i to 3
print newdate
This is a pointer variable
print newdate->month
print newdate->day + i
Arbitrary C expression
print $7
Access previous value
info locals
Show the value of all local variables
```

```
break foo
Put a breakpoint at the start of foo
continue
Continueexecution
print today
Display value of today
print main::today
Display value of today from main
step
print x.day
continue
```

Note one feature of

: After a breakpoint is reached or after single stepping, it lists the line that

will be executed next when you resume execution of your program, and not the last executed line.

That’s why

 was still not initialized the first time it was displayed. Single stepping one line

caused it to be initialized. Also note that declarations that initialize automatic variables are

considered executable lines (they actually do cause the compiler to produce executable code).

**Listing and Deleting Breakpoints**

Once set, breakpoints remain in a program until

 exits or until you delete them. You can see all

the breakpoints that you have set by using the

 command, as follows:

**Click here to view code image**

```
info break
```

You can delete a breakpoint at a particular line with the

 command followed by the line

number. You can delete a breakpoint at the start of a function by specifying the function’s name to the

 command instead:

**Click here to view code image**

```
clear 20
Remove breakpoint from line 20
info break
clear foo
Remove breakpoint on entry into foo
info break
```

**Getting a Stack Trace**

Sometimes, you’ll want to know exactly where you are in terms of the hierarchy of function calls

when a program gets interrupted. This is useful information when examining a core file. You can take

a look at the _call stack_ by using the

 command, which can be abbreviated as

. The

following is an example use of Program 17.5.

**Click here to view code image**

```
break foo
run
bt
Print stack trace
```

When the break is taken on entry to

, the

 command is entered. The output shows

two functions on the call stack:

 and

. As you can see, the arguments to the functions

are also listed. Various commands (such as

,

,

, and

) that are not

covered here allow you to work your way around in the stack so that you can more easily examine

arguments passed to a particular function or work with its local variables.

**Calling Functions and Setting Arrays and Structures**

You can use function calls in

 expressions as follows:

**Click here to view code image**

```
print foo(*newdate)
Call foo with date structure pointed to by newdate
```

Here, the function

 is as defined in Program 17.5.

You can assign values to an array or structure by listing them inside a set of curly braces, as follows:

**Click here to view code image**

```
print array
set var array = {100, 200}
print array
Unspecified values set to zero
print today
set var today={8, 8, 2014}
print today
```

**Getting Help with **`gdb`** Commands**

You can use the built-in

 command to get information about various commands or types of

commands (called _classes_ by

).

The command

, without any arguments, lists all the available classes:

**Click here to view code image**

```
help
```

Now, you can give the

 command one of those listed classes, as follows:

**Click here to view code image**

```
help breakpoints
```

Alternatively, you can specify a command, such as one from the previous list:

**Click here to view code image**

```
help break
```

So, you can see that you have a lot of help information built right in to the

 debugger. Be sure to

take advantage of it!

**Odds and Ends**

Many other features are available with

 that can’t be covered here for space reasons. These

include the ability to

 Set temporary breakpoints that are automatically removed when they are reached.

 Enable and disable breakpoints without having to clear them.

 Dump memory locations in a specified format.

 Set a watchpoint that allows for your program’s execution to be stopped whenever the value of

a specified expression changes (for example, when a variable changes its value).

 Specify a list of values to be displayed whenever the program stops.

 Set your own “convenience variables” by name.

In addition, if you are using an integrated development environment (IDE), most have their own

debugging tools, many of which are similar to the

 commands described in this chapter. It’s

impossible to cover each individual IDE in this chapter, so the best way to explore the options

available to you is run the debugging tools on your programs—even introduce some errors that you

have to hunt down with your debugger.

Table 17.1 lists the

 commands covered in this chapter. A leading bold character for a command

name shows how the command can be abbreviated.

**Table 17.1**** Common **`gdb`** Commands**

## 18. Object-Oriented Programming

Because object-oriented programming (or OOP) is so popular, and because many of the widely used

OOP languages—such as C++, C#, Java, and Objective-C—are based on the C language, a brief

introduction to this topic is presented here. The chapter starts with an overview about the concepts of

OOP, and then shows you a simple program in three of the four aforementioned OOP languages (I

picked the three that contain the word “C”!). The idea here is not to teach you how to program in

these languages or even to describe their main features so much as it is to give you a quick taste. This

chapter includes

 Understanding the basic concepts of OOP, including objects, classes, and methods.

 Explaining the basic differences between how a structured programming language approaches a

problem versus how an object-oriented language does it.

 Comparing how three different object-oriented languages, specifically Objective-C, C++, and

C#, approach a simple programming task.

**What Is an Object Anyway?**

An object is a _thing_. Think about object-oriented programming as a thing and something you want to

do to that thing. This is in contrast to a programming language such as C, more formally known as a

procedural programming language. In C, you typically think about what you want to do first (and

maybe write some functions to accomplish those tasks), and then you worry about the objects—almost

the opposite from object orientation.

As an example from everyday life, assume you own a car. That car is obviously an object—one that

you own. You don’t have just any car; you have a particular car that was manufactured from the

factory, perhaps in Detroit, perhaps in Japan, or perhaps someplace else. Your car has a vehicle

identification number (VIN) that uniquely identifies your car.

In object-oriented parlance, _your_ car is an _instance_ of a car. And continuing with the terminology, _car_

is the name of the _class_ from which this instance was created. So, each time a new car gets

manufactured, a new instance from the class of cars gets created. Each instance of the car is also

referred to as an _object_.

Now, your car might be silver, it might have a black interior, it might be a convertible or hardtop, and

so on. In addition, there are certain things, or actions, you do with your car. For example, you drive

your car, you fill it up with gas, you (hopefully) wash your car, you take it in for service, and so on.

This is depicted in Table 18.1.

**Table 18.1**** Actions on Objects**

The actions listed in Table 18.1 can be done with your car, and they can also be done with other cars.

For example, your sister can drive her car, wash it, fill it up with gas, and so on.

**Instances and Methods**

A unique occurrence of a class is an instance. The actions that you perform are called _methods._ In

some cases, a method can be applied to an instance of the class or to the class itself. For example,

washing your car applies to an instance (in fact, all of the methods listed in Table 18.1 are considered

instance methods). Finding out how many different types of cars a manufacturer makes applies to the

class, so it is a class method.

In C++, you invoke a method on an instance using the following notation:

```
Instancemethod
```

A C# method is invoked with the same notation as follows:

```
Instancemethod
```

An Objective-C message call follows this format:

```
Instance
method
```

Go back to the previous list and write a message expression in this new syntax. Assume that

 is an object from the

 class. Table 18.2 shows what message expressions might look

like in the three OOP languages.

**Table 18.2**** Message Expressions in OOP Languages**

And if your sister has a car, called

, for example, then she can invoke the same methods on

her car, as follows:

**Click here to view code image**

This is one of the key concepts behind object-oriented programming (that is, applying the same

methods to different objects).

Another key concept, known as polymorphism, allows you to send the same message to instances

from different classes. For example, if you have a

 class, and an instance from that class called

, then polymorphism allows you to write the following message expressions in C++:

The key here is that you can write a method for the

 class that knows about servicing a boat, that

can be (and probably is) completely different from the method in the

 class that knows how to

service a car. This is the key to polymorphism.

The important distinction for you to understand about OOP languages versus C, is that in the former

case you are working with objects, such as cars and boats. In the latter, you are typically working

with functions (or procedures). In a so-called procedural language like C, you might write a function

called

 and then inside that function write separate code to handle servicing different

vehicles, such as cars, boats, or bicycles. If you ever want to add a new type of vehicle, you have to

modify all functions that deal with different vehicle types. In the case of an OOP language, you just

define a new class for that vehicle and add new methods to that class. You don’t have to worry about

the other vehicle classes; they are independent of your class, so you don’t have to modify their code

(to which you might not even have access).

The classes you work with in your OOP programs will probably not be cars or boats. More likely,

they’ll be objects such as windows, rectangles, clipboards, and so on. The messages you’ll send (in a

language like C#) will look like this:

**Click here to view code image**

**Writing a C Program to Work with Fractions**

Suppose you need to write a program to work with fractions. Perhaps you need to deal with adding,

subtracting, multiplying them, and so on. You could define a structure to hold a fraction, and then

develop a set of functions to manipulate them.

The basic setup for a fraction using C might look like Program 18.1. Program 18.1 sets the numerator

and denominator and then displays the value of the fraction.

```
Program 18.1 Working with Fractions in C
```

**Click here to view code image**

```
Program 18.1 Output
```

The next three sections illustrate how you might work with fractions in Objective-C, C++, and C#,

respectively. The discussion about OOP that follows the presentation of Program 18.2 applies to OOP

in general, so you should read these sections in order.

**Defining an Objective-C Class to Work with Fractions**

The Objective-C language was invented by Brad Cox in the early 1980s. The language was based on

a language called SmallTalk-80 and was licensed by NeXT Software in 1988. When Apple acquired

NeXT in 1988, it used NEXTSTEP as the basis for its Mac OS X operating system. Most of the

applications found today on Mac OS X, as well as a number of iPad and iPhone apps, are written in

Objective-C.

Program 18.2 shows how you can define and use a

 class in Objective-C.

```
Program 18.2 Working with Fractions in Objective-C
```

**Click here to view code image**

```
Program 18.2 Output
```

**Click here to view code image**

As you can see from the comments in Program 18.2, the program is logically divided into three

sections: the @interface section, the @implementation section, and the program section. These

sections are typically placed in separate files. The @interface section is usually put into a header file

that gets included in any program that wants to work with that particular class. It tells the compiler

what variables and methods are contained in the class.

The @implementation section contains the actual code that implements these methods. Finally, the

program section contains the program code to carry out the intended purpose of the program.

The name of the new class is

, and its parent class is

. Classes inherit methods

and variables from their parents.

As you can see in the @interface section, the declarations

say that a

 object has two integer members called

 and

.

The members declared in this section are known as the instance variables. Each time you create a

new object, a new and unique set of instance variables is created. Therefore, if you have two

fractions, one called

 and another called

, each has its own set of instance variables.

That is,

 and

 each has its own separate

 and

.

You have to define methods to work with your fractions. You need to be able to set the value of a

fraction to a particular value. Because you don’t have direct access to the internal representation of a

fraction (in other words, direct access to its instance variables), you must write methods to set the

numerator and denominator (these are known as _setters_). You also need methods to retrieve the

values of your instance variables (such methods are known as _getters_).1

1. _You can get direct access to the instance variables, but it’s generally considered poor programming practice._

The fact that the instance variables for an object are kept hidden from the user of the object is another

key concept of OOP known as _data encapsulation_. This assures someone extending or modifying a

class that all the code that accesses the data (that is, the instance variables) for that class is contained

in the methods. Data encapsulation provides a nice layer of insulation between the programmer and

the class developer.

Here’s what one such setter method declaration looks like:

The leading minus sign () says that the method is an instance method. The only other option is a plus

sign (), which indicates a class method. A class method is one that performs some operation on the

class itself, such as creating a new instance of the class. This is similar to manufacturing a new car, in

that the car is the class and you want to create a new one—which would be a class method.

An instance method performs some operation on a particular instance of a class, such as setting its

value, retrieving its value, displaying its value, and so on. Referring to the car example, after you

have manufactured the car, you might need to fill it with gas. The operation of filling it with gas is

performed on a particular car, so it is analogous to an instance method.

When you declare a new method (and similar to declaring a function), you tell the Objective-C

compiler whether the method returns a value, and if it does, what type of value it returns. This is done

by enclosing the return type in parentheses after the leading minus or plus sign. So, the declaration

specifies that the instance method called

 returns an integer value. Similarly, the line

**Click here to view code image**

defines a method that doesn’t return a value that can be used to set the numerator of your fraction.

When a method takes an argument, you append a colon to the method name when referring to the

method. Therefore, the correct way to identify these two methods is

 and

—each of which takes a single argument. Also, the identification of the

numerator and denominator methods without a trailing colon indicates that these methods do not take

any arguments.

The

 method takes the integer argument you called

 and simply stores it in the

instance variable

. Similarly,

 stores the value of its argument

 in the instance variable

. Note that methods have direct access to their

instance variables.

The last method defined in your Objective-C program is called

. Its use is to display the value

of a fraction. As you see, it takes no arguments and returns no results. It simply uses

 to

display the numerator and denominator of the fraction, separated by a slash.

Inside

, you define a variable called

 with the following line:

This line says that

 is an object of type

; that is,

 is used to store

values from your new

 class. The asterisk () in front of

 says that

 is actually a pointer to a

. In fact, it points to the structure that contains the data

for a particular instance from the

 class.

Now that you have an object to store a

, you need to create one, just like you ask the

factory to build you a new car. This is done with the following line:

You want to allocate memory storage space for a new fraction. The expression

sends a message to your newly created

 class. You are asking the

 class to

apply the new method, but you never defined a new method, so where did it come from? The method

was inherited from a parent class.

You are now ready to set the value of your

. The program lines

do just that. The first message statement sends the

 message to

. The

argument that is supplied is the value . Control is then sent to the

 method you

defined for your

 class. The Objective-C runtime system knows that it is the method from

this class to use because it knows that

 is an object from the

 class.

Inside the

 method, the single program line in that method takes the value passed

in as the argument and stores it in the instance variable

. So, you have effectively set the

numerator of

 to .

The message that invokes the

 method on

 follows next, and works in

a similar way.

With the fraction being set, Program 18.2 then calls the two getter methods

 and

 to retrieve the values of the corresponding instance variables from

. The

results are then passed to

 to be displayed.

The program next invokes the

 method. This method displays the value of the fraction that is

the receiver of the message. Even though you saw in the program how the numerator and denominator

could be retrieved using the getter methods, a separate

 method was also added to the

definition of the

 class for illustrative purposes.

The last message in the program

frees the memory that was used by your

 object.

**Defining a C++ Class to Work with Fractions**

Program 18.3 shows how a program to implement a

 class might be written using the C++

language. C++ was invented by Bjarne Stroustroup at Bell Laboratories, and was the first object-

oriented programming language based on C—at least to my knowledge! Note when compiling this

program—if you are using an integrated development environment (IDE) that can compile C and C++

programs, and you have been writing C programs to this point, your IDE might try to save the program

as a .c file. That would then generate a series of error messages that can be avoided by saving the file

with a .cpp extension, ensuring that your IDE compiles the program as a C++ program.

```
Program 18.3 Working with Fractions in C++
```

**Click here to view code image**

```
Program 18.3 Output
```

**Click here to view code image**

The C++ members (instance variables)

 and

 are labeled

 to

enforce data encapsulation; that is, to prevent them from being directly accessed from outside the

class.

The

 method is declared as follows:

**Click here to view code image**

The method is preceded by the notation

 to identify that it belongs to the

class.

A new instance of a

 is created like a normal variable in C, as in the following

declaration in

:

The numerator and denominator of the fraction are then set to 1 and 3, respectively, with the following

method calls:

The value of the fraction is then displayed using the fraction’s

 method.

Probably the oddest-appearing statement from Program 18.3 occurs inside the

 method as

follows:

**Click here to view code image**

 is the name of the standard output stream, analogous to

 in C. The

 is known as the

_stream insertion operator_, and it provides an easy way to get output. You might recall that

 is also

C’s left shift operator. This is one significant aspect of C++: a feature known as _operator_

_overloading_ that allows you to define operators that are associated with a class. Here, the left shift

operator is overloaded so that when it is used in this context (that is, with a stream as its left

operand), it invokes a method to write a formatted value to an output stream, instead of trying to

actually perform a left shift operation.

As another example of overloading, you might want to override the addition operator  so that if you

try to add two fractions together, as in

an appropriate method from your

 class is invoked to handle the addition.

Each expression that follows the

 is evaluated and written to the standard output stream. In this

case, first the string

 gets written, followed by the

fraction’s numerator, followed by a , the fraction’s denominator, and then a newline character.

The C++ language is rich with features. Consult Appendix E, “Resources,” for recommendations on a

good tutorial.

Note that in the previous C++ example, the getter methods

 and

 were defined in the

 class but were not used.

**Defining a C# Class to Work with Fractions**

As the final example in this chapter, Program 18.4 shows the fraction example written in C#, a

programming language developed by Microsoft, Inc. C# is part of Microsoft’s Visual Studio suite and

is a key development tool in the .NET Framework. If you want to try C#, visit

www.visualstudio.com/en-US/products/visual-studio-express-vs to download a free express version

of the full product.

```
Program 18.4 Working with Fractions in C#
```

**Click here to view code image**

```
Program 18.4 Output
```

**Click here to view code image**

You can see the C# program looks a little different from the other two OOP programs, but you can

probably still determine what’s happening. The

 class definition begins by declaring the

two instance variables

 and

 as

. The

 and

 methods each have their getter and setter method defined as _properties_. Take a

closer look at

:

The “get” code is executed when the value of the numerator is needed in an expression, such as in

The “set” code is executed when a value is assigned to the method, as in

The actual value that is assigned gets stored in the variable

 when the method gets called.

Note that parentheses do not follow the setter and getter methods here.

Naturally, you can define methods that optionally take arguments, or setter methods that take multiple

arguments. For example, this C# method invocation might be used to set the value of a fraction to 2/5

with a single call:

Returning to Program 18.4, the statement

**Click here to view code image**

is used to create a new instance from the

 class and assign the result to the

variable

. The

 is then set to 1/3 using the

’s setters.

The

 method is invoked next on

 to display the value of the fraction. Inside the

 method, the

 method from the

 class is used to display output. Similar

to

’s  notation,

 specifies in the string where the first value is to be substituted,

where the second value is to be displayed, and so on. Unlike the

 routine, you don’t need to

worry here about the types being displayed.

As with the C++ example, the getter methods for the C#

 class were not exercised here.

They were included for illustrative purposes.

This concludes this brief introduction to object-oriented programming. Hopefully, this chapter has

given you a better idea about what object-oriented programming is all about and how programming in

an OOP language differs from a language such as C. You have seen how you can write a simple

program in one of three OOP languages to work with objects that represent fractions. If you were

serious about working with fractions in your programs, you would probably extend your class

definition to support operations such as addition, subtraction, multiplication, division, inversion, and

reduction of fractions, for example. This would be a relatively straightforward task for you to do.

To continue your studies further, get a good tutorial on a particular OOP language, such as one listed

in Appendix E.

## A. C Language Summary

This section summarizes the C language in a format suitable for quick reference. It is not intended that

this section be a complete definition of the language, but rather a more informal description of its

features. You should thoroughly read the material in this section after you have completed the text.

Doing so not only reinforces the material you have learned, but also provides you with a better global

understanding of C.

This summary is based on the ANSI C11 (ISO/IEC 9899:2011) standard.

**1.0 Digraphs and Identifiers**

**1.1 Digraph Characters**

Table A.1 lists special two-character sequences (digraphs) that are equivalent to the listed single-

character punctuators.

**Table A.1**** Digraph Characters**

**1.2 Identifiers**

An _identifier_ in C consists of a sequence of letters (upper- or lowercase), _universal character names_

(Section 1.2.1), digits, or underscore characters. The first character of an identifier must be a letter,

underscore, or a universal character name. The first 31 characters of an identifier are guaranteed to

be significant in an external name, and the first 63 characters are guaranteed to be significant for an

internal identifier or macro name.

**1.2.1 Universal Character Names**

A universal character name is formed by the characters

 followed by four hexadecimal numbers or

the characters

 followed by eight hexadecimal numbers. If the first character of an identifier is

specified by a universal character, its value cannot be that of a digit character. Universal characters,

when used in identifier names, can also not specify a character whose value is less than A016 (other

than 2416, 4016, or 6016) or a character in the range D80016 through DFFF16, inclusive.

Universal character names can be used in identifier names, character constants, and character strings.

**1.2.2 Keywords**

The identifiers listed in Table A.2 are keywords that have a special meaning to the C compiler.

**Table A.2**** Keywords**

**2.0 Comments**

You can insert comments into a program in two ways. A comment can begin with the two characters

. Any characters that follow on the line are ignored by the compiler.

A comment can also begin with the two characters

 and end when the characters

 are

encountered. Any characters can be included inside the comment, which can extend over multiple

lines of the program. A comment can be used anywhere in the program where a blank space is

allowed. Comments, however, cannot be nested, which means that the first

 characters encountered

end the comment, no matter how many

 characters you use.

**3.0 Constants**

**3.1 Integer Constants**

An integer constant is a sequence of digits, optionally preceded by a plus or minus sign. If the first

digit is , the integer is taken as an octal constant, in which case all digits that follow must be from

to . If the first digit is  and is immediately followed by the letter  (or ), the integer is taken as a

hexadecimal constant, and the digits that follow can be in the range from  to  or from  to  (or

from  to ).

The suffix letter  or  can be added to the end of a decimal integer constant to make it a

constant. If the value can’t fit into a

, it’s treated as a

. If the suffix

letter  or  is added to the end of an octal or a hexadecimal constant, it is taken as a

 if it

can fit; if it cannot fit, it is taken as a

. Finally, if it cannot fit in a

, it is taken as an

 constant.

The suffix letters

 or

 can be added to the end of a decimal integer constant to make it a

. When added to the end of an octal or a hexadecimal constant, it is taken as a

 first, and if it cannot fit there, it is taken as an

 constant.

The suffix  or  can be added to the end of an integer constant to make it

. If the constant

is too large to fit inside an

, it’s taken as an

. If it’s too

large for an

, it’s taken as an

.

Both an

 and a

 suffix can be added to an integer constant to make it an

. If the constant is too large to fit in an

, it’s taken as an

.

Both an

 and a

 suffix can be added to an integer constant to make it an

.

If an unsuffixed decimal integer constant is too large to fit into a

, it is treated as a

. If it’s too large to fit into a

, it’s treated as a

.

If an unsuffixed octal or hexadecimal integer constant is too large to fit into a

, it is

treated as an

. If it’s too large to fit into an

, it’s treated as a

, and if it’s too large to fit into a

, it’s treated as an

.

If it’s too large for an

, it’s taken as a

. Finally, if it’s too

large to fit into a

, the constant is treated as an

.

**3.2 Floating-Point Constants**

A floating-point constant consists of a sequence of decimal digits, a decimal point, and another

sequence of decimal digits. A minus sign can precede the value to denote a negative value. Either the

sequence of digits before the decimal point or after the decimal point can be omitted, but not both.

If the floating-point constant is immediately followed by the letter  (or ) and an optionally signed

integer, the constant is expressed in scientific notation. This integer (the _exponent_) represents the

power of 10 by which the value preceding the letter  (the _mantissa_) is multiplied (for example,

`−` represents 1.5 × 10−2 or .015).

A _hexadecimal_ floating constant consists of a leading

 or

, followed by one or more decimal or

hexadecimal digits, followed by a  or , followed by an optionally signed binary exponent. For

example, 0x3p10 represents the value 3 × 210.

Floating-point constants are treated as

 precision values by the compiler. The suffix letter

or  can be added to specify a

 constant instead of a

 constant. The suffix letter  or

 can be added to specify a

 constant.

**3.3 Character Constants**

A character enclosed within single quotation marks is a character constant. How the inclusion of more

than one character inside the single quotation marks is handled is implementation-defined. A

universal character (Section 1.2.1) can be used in a character constant to specify a character not

included in the standard character set.

**3.3.1 Escape Sequences**

Special escape sequences are recognized and are introduced by the backslash character. These

escape sequences are listed in Table A.3.

**Table A.3**** Special Escape Sequences**

In the octal character case, from one to three octal digits can be specified. In the last three cases,

hexadecimal digits are used.

**3.3.2 Wide Character Constants**

A _wide character constant_ is written as

`x`. The type of such a constant is

, as defined

in the standard header file

. Wide character constants provide a way to express a

character from a character set that cannot be fully represented with the normal

 type.

**3.4 Character String Constants**

A sequence of zero or more characters enclosed within double quotation marks represents a character

string constant. Any valid character can be included in the string, including any of the escape

characters listed previously. The compiler automatically inserts a null character (

) at the end of

the string.

Normally, the compiler produces a pointer to the first character in the string and the type is “pointer to

.” However, when the string constant is used with the

 operator to initialize a character

array, or with the  operator, the type of the string constant is “array of

.”

Character string constants cannot be modified by the program.

**3.4.1 Character String Concatenation**

The preprocessor automatically concatenates adjacent character string constants together. The strings

can be separated by zero or more whitespace characters. So, the following three strings

are equivalent to the single string

after concatenation.

**3.4.2 Multibyte Characters**

Implementation-defined sequences of characters can be used to _shift_ back and forth between different

states in a character string so that multibyte characters can be included.

**3.4.3 Wide Character String Constants**

Character string constants from an extended character set are expressed using the format

.

The type of such a constant is “pointer to

,” where

 is defined in

.

**3.5 Enumeration Constants**

An identifier that has been declared as a value for an enumerated type is taken as a constant of that

particular type and is otherwise treated as type

 by the compiler.

**4.0 Data Types and Declarations**

This section summarizes the basic data types, derived data types, enumerated data types, and

. Also summarized in this section is the format for declaring variables.

**4.1 Declarations**

When defining a particular structure, union, enumerated data type, or

, the compiler does

not automatically reserve any storage. The definition merely tells the compiler about the particular

data type and (optionally) associates a name with it. Such a definition can be made either inside or

outside a function. In the former case, only the function knows of its existence; in the latter case, it is

known throughout the remainder of the file.

After the definition has been made, variables can be declared to be of that particular data type. A

variable that is declared to be of _any_ data type _does_ have storage reserved for it, unless it is an

 declaration, in which case it might or might not have storage allocated (see Section 6.0).

The language also enables storage to be allocated at the same time that a particular structure, union,

or enumerated data type is defined. This is done by simply listing the variables before the terminating

semicolon of the definition.

**4.2 Basic Data Types**

The basic C data types are summarized in Table A.4. A variable can be declared to be of a particular

basic data type using the following format:

```
initial_value
```

**Table A.4**** Summary of Basic Data Types**

The assignment of an initial value to the variable is optional, and is subject to the rules summarized in

Section 6.2. More than one variable can be declared at once using the following general format:

**Click here to view code image**

```
initial_value
initial_value
```

Before the type declaration, an optional storage class might also be specified, as summarized in

Section 6.2. If a storage class is specified, and the type of the variable is

, then

 can be

omitted. For example,

declares

 to be a

 variable.

Note that the

 modifier can also be placed in front of the

,

,

,

and

 types. Because these types are signed by default anyway, this has no effect.

 and

 data types enable complex and imaginary numbers to be declared

and manipulated, with functions in the library for supporting arithmetic on these types. Normally, you

should include the file

 in your program, which defines macros and declares

functions for working with complex and imaginary numbers. For example, a

variable

 can be declared and initialized to the value

 with a statement such as:

**Click here to view code image**

Library routines such as

 and

 can then be used to extract the real and imaginary part of

, respectively.

An implementation is not required to support types

 and

, or it can

optionally support one but not the other.

The header file

 can be included in a program to make working with Boolean

variables easier. In that file, the macros

,

, and

 are defined, enabling you to write

statements such as:

**4.3 Derived Data Types**

A derived data type is one that is built up from one or more of the basic data types. Derived data

types are arrays, structures, unions, and pointers. A function that returns a value of a specified type is

also considered a derived data type. Each of these, with the exception of functions, is summarized in

the following sections. Functions are separately covered in Section 7.0.

**4.3.1 Arrays**

**Single-Dimensional Arrays**

Arrays can be defined to contain any basic data type or any derived data type. Arrays of functions are

not permitted (although arrays of function pointers are).

The declaration of an array has the following basic format:

**Click here to view code image**

```
namen
```

The expression `n` determines the number of elements in the array `name` and can be omitted provided

a list of initial values is specified. In such a case, the size of the array is determined based on the

number of initial values listed or on the largest index element referenced if _designated initializers_

are used.

Each initial value must be a constant expression if a global array is defined. There can be fewer

values in the initialization list than there are elements in the array, but there cannot be more. If fewer

values are specified, only that many elements of the array are initialized. The remaining elements are

set to .

A special case of array initialization occurs in the event of character arrays, which can be initialized

by a constant character string. For example,

declares

 as an array of characters. This array is initialized to the characters

,

,

,

,

, and

, respectively.

If you explicitly dimension the character array and don’t leave room for the terminating null, the

compiler does not place a null at the end of the array:

This declares

 as an array of six characters and sets its elements to the characters

,

,

,

,

, and

, respectively.

By enclosing an element number in a pair of brackets, specific array elements can be initialized in any

order. For example

**Click here to view code image**

defines a 10-element array called  (based on the highest index into the array), and initializes the last

element to the value of

 (1234), and the first three elements to , , and , respectively.

**4.3.1.1 Variable-Length Arrays**

Inside a function or block, you can dimension an array using an expression containing variables. In

that case, the size is calculated at runtime. For example, the function

defines an automatic array called

 with a size of  elements, where  is evaluated at

runtime, and might vary between function calls. Variable-length arrays cannot be initialized at the time

they are declared.

**4.3.1.2 Multidimensional Arrays**

The general format for declaring a multidimensional array is as follows:

**Click here to view code image**

```
initializationList
```

The array `name` is defined to contain _d1 x d2 x ... x dn_ elements of the specified type. For example,

defines a three-dimensional array,

, containing 200 integers.

A particular element is referenced from a multidimensional array by enclosing the desired subscript

for each dimension in its own set of brackets. For example, the statement

stores 100 in the indicated element of the array

.

Multidimensional arrays can be initialized in the same manner as one-dimensional arrays. Nested

pairs of braces can be used to control the assignment of values to the elements in the array.

The following declares

 to be a two-dimensional array containing four rows and three

columns:

Elements in the first row of

 are set to the values , , and , respectively; elements in the

second row are set to the values , , and , respectively; and in the third row, elements are set to the

values , , and , respectively. The elements in the fourth row are set to  because no values are

specified for that row. The declaration

**Click here to view code image**

initializes

 to the same values because the elements of a multidimensional array are

initialized in “dimension-order”; that is, from leftmost to rightmost dimension.

The declaration

sets the first element of the first row of

 to , the first element of the second row to , and

the first element of the third row to . All remaining elements are set to  by default.

Finally, the declaration

**Click here to view code image**

initializes the indicated elements of the matrix to the specified values.

**4.3.2 Structures**

The general format for declaring a structure is as follows:

```
name
memberDeclaration
memberDeclaration
```

The structure `name` is defined to contain the members as specified by each

`memberDeclaration`. Each such declaration consists of a type specification followed by a list of

one or more member names.

Variables can be declared at the time that the structure is defined simply by listing them before the

terminating semicolon, or they can subsequently be declared using the format

```
name
```

This format cannot be used if `name` is omitted when the structure is defined. In that case, all

variables of that structure type must be declared with the definition.

The format for initializing a structure variable is similar to that for arrays. Its members can be

initialized by enclosing the list of initial values in a pair of curly braces. Each value in the list must

be a constant expression if a global structure is initialized.

The declaration

defines a structure called

 and a

 variable called

 with initial values

as specified. Specific members can be designated for initialization in any order with the notation

in the initialization list, as in

**Click here to view code image**

The declaration

**Click here to view code image**

declares

 to contain 1,000

 structures, with the first three elements initialized to

the specified character string pointers. Using designated initializers, you could have also written it

like this:

**Click here to view code image**

or equivalently like this:

**Click here to view code image**

An automatic structure variable can be initialized to another structure of the same type like this:

**Click here to view code image**

This declares the

 structure variable

 and assigns to it the contents of the

(previously declared)

 structure variable

.

A `memberDeclaration` that has the format

defines a `field` that is `n` bits wide inside the structure, where `n` is an integer value. Fields can be

packed from left to right on some machines and from right to left on others. If `fieldName` is

omitted, the specified number of bits are reserved, but cannot be referenced. If `fieldName` is

omitted and `n` is , the field that follows is aligned on the next storage _unit_ boundary, where a _unit_ is

implementation-defined. The type of field can be

,

,

, or

. It is implementation-defined whether an

 field is treated as

 or

. The

address operator () cannot be applied to a field, and arrays of fields cannot be defined.

**4.3.3 Unions**

The general format for declaring a union is as follows:

```
name
memberDeclaration
memberDeclaration
```

This defines a union called `name` with members as specified by each `memberDeclaration`.

Each member of the union shares overlapping storage space, and the compiler takes care of ensuring

that enough space is reserved to contain the largest member of the union.

Variables can be declared at the time that the union is defined, or they can be subsequently declared

using the notation

provided the union was given a name when it was defined.

It is the programmer’s responsibility to ensure that the value retrieved from a union is consistent with

the last value that was stored inside the union. The _first_ member of a union can be initialized by

enclosing the initial value, which, in the case of a global union variable, must be a constant

expression, inside a pair of curly braces:

This declares the union variable

 and sets the  member to hexadecimal

. A

different member can be initialized instead by specifying the member name, as in

**Click here to view code image**

An automatic union variable can also be initialized to a union of the same type, as in

**4.3.4 Pointers**

The basic format for declaring a pointer variable is as follows:

The identifier `name` is declared to be of type “pointer to `type`,” which can be a basic data type, or a

derived data type. For example,

declares

 to be a pointer to an

, and the declaration

declares

 to be a pointer to an

 structure.

Pointers that point to elements in an array are declared to point to the type of element contained in the

array. For example, the previous declaration of

 can also be used to declare a pointer into an array

of integers.

More advanced forms of pointer declarations are also permitted. For example, the declaration

declares

 to be an array of 100 character pointers, and the declaration

declares

 to be a pointer to a function that returns an

 structure and that takes a single

 argument.

A pointer can be tested to see if it’s null by comparing it against a constant expression whose value is

. The implementation can choose to internally represent a null pointer with a value other than .

However, a comparison between such an internally represented null pointer and a constant value of

must prove equal.

The manner in which pointers are converted to integers, and integers are converted to pointers, is

machine dependent, as is the size of the integer required to hold a pointer.

The type “pointer to

” is the generic pointer type. The language guarantees that a pointer of any

type can be assigned to a

 pointer and back again without changing its value.

Other than this special case, assignment of different pointer types is not permitted, and typically

results in a warning message from the compiler if attempted.

**4.4 Enumerated Data Types**

The general format for declaring enumerated data types is as follows:

**Click here to view code image**

The enumerated type `name` is defined with enumeration values `enum_1, enum_2`, ..., each of

which is an identifier or an identifier followed by an equal sign and a constant expression.

`variableList` is an optional list of variables (with optional initial values) declared to be of type

`name`.

The compiler assigns sequential integers to the enumeration identifiers starting at zero. If an identifier

is followed by  and a constant expression, the value of that expression is assigned to the identifier.

Subsequent identifiers are assigned values beginning with that constant expression plus 1.

Enumeration identifiers are treated as constant integer values by the compiler.

If it is desired to declare variables to be of a previously defined (and named) enumeration type, the

construct

can be used.

A variable declared to be of a particular enumerated type can only be assigned a value of the same

data type, although the compiler might not flag this as an error.

**4.5 The **`typedef`** Statement**

The

 statement is used to assign a new name to a basic or derived data type. The

does not define a new type but simply a new name for an existing type. Therefore, variables declared

to be of the newly named type are treated by the compiler exactly as if they were declared to be of the

type associated with the new name.

In forming a

 definition, proceed as though a normal variable declaration were being made.

Then, place the new type name where the variable name would normally appear. Finally, in front of

everything, place the keyword

.

As an example,

associates the name

 with a structure containing two floating-point members called  and .

Variables can subsequently be declared to be of type

, as in

**4.6 Type Modifiers **`const`**, **`volatile`**, and **`restrict`

The keyword

 can be placed before a type declaration to tell the compiler that the value

cannot be modified. So the declaration

declares

 to be a constant integer (that is, it won’t be set to anything else during the program’s

execution). The compiler is _not_ required to flag attempts to change the value of a

 variable.

The

 modifier explicitly tells the compiler that the value changes (usually dynamically).

When a

 variable is used in an expression, its value is accessed each place it appears.

To declare

 to be of type “

 pointer to

,” write

The

 keyword can be used with pointers. It is a hint to the compiler for optimization (like

the

 keyword for variables). The

 keyword specifies to the compiler that the

pointer is the only reference to a particular object; that is, it is not referenced by any other pointer

within the same scope. The lines

tell the compiler that for the duration of the scope in which

 and

 are defined,

they will never access the same value. Their use for pointing to integers (in an array, for example) is

mutually exclusive.

**5.0 Expressions**

Variable names, function names, array names, constants, function calls, array references, and structure

and union references are all considered expressions. Applying a unary operator (where appropriate)

to one of these expressions is also an expression, as is combining two or more of these expressions

with a binary or ternary operator. Finally, an expression enclosed within parentheses is also an

expression.

An expression of any type other than

 that identifies a data object is called an

. If it can

be assigned a value, it is known as a _modifiable lvalue_.

Modifiable lvalue expressions are required in certain places. The expression on the left-hand side of

an assignment operator must be a modifiable lvalue. Furthermore, the increment and decrement

operators can only be applied to modifiable lvalues, as can the unary address operator  (unless it’s a

function).

**5.1 Summary of C Operators**

Table A.5 summarizes the various operators in the C language. These operators are listed in order of

decreasing precedence. Operators grouped together have the same precedence.

**Table A.5**** Summary of C Operators**

As an example of how to use Table A.5, consider the following expression:

The multiplication operator has higher precedence than both the bitwise OR and bitwise AND

operators because it appears above both of these in Table A.5. Similarly, the bitwise AND operator

has higher precedence than the bitwise OR operator because the former appears above the latter in

the table. Therefore, this expression is evaluated as

Now consider the following expression:

Because the modulus and multiplication operator appear in the same grouping in Table A.5, they have

the same precedence. The associativity listed for these operators is left to right, indicating that the

expression is evaluated as

As another example, the expression

is evaluated as

because the

 operator has higher precedence than the

 operator.

Finally, because the assignment operators group from right to left, the statement

is evaluated as

which has the net result of setting the values of  and  to . In the case of the expression

it is not defined whether the compiler evaluates the left side of the plus operator or the right side first.

Here, the way that it’s done affects the result because the value of  might be incremented before

 is evaluated.

Another case in which the order of evaluation is not defined is in the following expression:

In this situation, it is not defined whether the value of  is incremented before or after its value is

used to index into .

The order of evaluation of function arguments is also undefined. Therefore, in the function call

 might be incremented first, thereby causing the same value to be sent as the two arguments to the

function.

The C language guarantees that the

 and

 operators are evaluated from left to right. Furthermore,

in the case of

, it is guaranteed that the second operand is not evaluated if the first is ; and in the

case of

, it is guaranteed that the second operand is not evaluated if the first is nonzero. This fact is

worth bearing in mind when forming expressions such as

**Click here to view code image**

because, in this case,

 is called only if the value of

 is . To take another

example, if the array  is defined to contain  elements, the statement that begins

**Click here to view code image**

references the element contained in the array only if

 is a valid subscript in the array.

**5.2 Constant Expressions**

A constant expression is an expression in which each of the terms is a constant value. Constant

expressions are _required_ in the following situations:

**1.** As the value after a case in a

 statement

**2.** For specifying the size of an array that is initialized or globally declared

**3.** For assigning a value to an enumeration identifier

**4.** For specifying the bit field size in a structure definition

**5.** For assigning initial values to static variables

**6.** For assigning initial values to global variables

**7.** As the expression following the

 in a

 preprocessor statement

In the first four cases, the constant expression must consist of integer constants, character constants,

enumeration constants, and

 expressions. The only operators that can be used are the

arithmetic operators, the bitwise operators, the relational operators, the conditional expression

operator, and the type cast operator. The

 operator cannot be used on an expression with a

variable-length array because the result is evaluated at runtime and is, therefore, not a constant

expression.

In the fifth and sixth cases, in addition to the rules cited earlier, the address operator can be implicitly

or explicitly used. However, it can only be applied to global or static variables or functions. So, for

example, the expression

is a valid constant expression, provided that  is a global or static variable. Furthermore, the

expression

is a valid constant expression if  is a global or static array. Finally, because

 is equivalent to

the expression ,

is also a valid constant expression.

For the last situation that requires a constant expression (after the

), the rules are the same as for

the first four cases, except the

 operator, enumeration constants, and the type cast operator

cannot be used. However, the special

 operator is permitted (see Section 9.2.3).

**5.3 Arithmetic Operators**

Given that

are expressions of any basic data type except

;

are expressions of any integer data type;

then the expression

negates the value of

gives the value of

adds  with

subtracts  from

multiplies  by

divides  by

gives the remainder of  divided by

In each expression, the usual arithmetic conversions are performed on the operands (see Section

5.17). If  is unsigned, `−` is calculated by first applying integral promotion to it, subtracting it from

the largest value of the promoted type, and adding 1 to the result.

If two integral values are divided, the result is truncated. If either operand is negative, the direction of

the truncation is not defined (that is, −3 / 2 might produce −1 on some machines and −2 on others);

otherwise, truncation is always toward zero (3 / 2 always produces 1). See Section 5.15 for a

summary of arithmetic operations with pointers.

**5.4 Logical Operators**

Given that

are expressions of any basic data type except

, or are both pointers

then the expression

has the value  if both  and  are nonzero, and  otherwise (and  is evaluated only if  is

nonzero)

has the value  if either  or  is nonzero, and  otherwise (and  is evaluated only if  is

zero)

has the value  if  is zero, and  otherwise

The usual arithmetic conversions are applied to  and  (see Section 5.17). The type of the result in

all cases is

.

**5.5 Relational Operators**

Given that

are expressions of any basic data type except

, or are both pointers

then the expression

has the value  if  is less than , and  otherwise

has the value  if  is less than or equal to , and  otherwise

has the value  if  is greater than , and  otherwise

has the value  if  is greater than or equal to , and  otherwise

has the value  if  is equal to , and  otherwise

has the value  if  is not equal to , and  otherwise

The usual arithmetic conversions are performed on  and  (see Section 5.17). The first four

relational tests are only meaningful for pointers if they both point into the same array or to members

of the same structure or union. The type of the result in each case is

.

**5.6 Bitwise Operators**

Given that

are expressions of any integer data type

then the expression

performs a bitwise AND of  and

performs a bitwise OR of  and

performs a bitwise XOR of  and

takes the ones complement of

shifts  to the left  bits

shifts  to the right  bits

The usual arithmetic conversions are performed on the operands, except with

 and

, in which

case just integral promotion is performed on each operand (see Section 5.17). If the shift count is

negative or is greater than or equal to the number of bits contained in the object being shifted, the

result of the shift is undefined. On some machines, a right shift is arithmetic (sign fill) and on others

logical (zero fill). The type of the result of a shift operation is that of the promoted left operand.

**5.7 Increment and Decrement Operators**

Given that

is a modifiable

 expression, whose type is not qualified as

then the expression

increments

 and then uses its value as the value of the expression

uses

 as the value of the expression and then increments

decrements

 and then uses its value as the value of the expression

uses

 as the value of the expression and then decrements

Section 5.15 describes these operations on pointers.

**5.8 Assignment Operators**

Given that

is a modifiable

 expression, whose type is not qualified as

```
op
```

is any operator that can be used as an assignment operator (see Table A.5)

is an expression

then the expression

stores the value of  into

`op`=

applies `op` to

 and , storing the result in

In the first expression, if  is one of the basic data types (except

), it is converted to match the

type of

. If

 is a pointer,  must be a pointer to the same type as

, a

 pointer, or the _null_

pointer.

If

 is a

 pointer,  can be of any pointer type. The second expression is treated as if it were

written

```
op
```

, except

 is only evaluated once (consider

).

**5.9 Conditional Operators**

Given that

are expressions

then the expression

has as its value  if  is nonzero, and  otherwise; only expression  or  is evaluated

Expressions  and  must be of the same data type. If they are not, but are both arithmetic data types,

the usual arithmetic conversions are applied to make their types the same. If one is a pointer and the

other is zero, the latter is taken as a null pointer of the same type as the former. If one is a pointer to

 and the other is a pointer to another type, the latter is converted to a pointer to

, and that

is the resulting type.

**5.10 Type Cast Operator**

Given that

```
type
```

is the name of a basic data type, an enumerated data type (preceded by the keyword

), a

-defined type, or is a derived data type

is an expression

then the expression

```
type
```

converts  to the specified type

**5.11 **`sizeof`** Operator**

Given that

```
type
```

is as described previously

is an expression

then the expression

```
type
```

has as its value the number of bytes needed to contain a value of the specified type

has as its value the number of bytes required to hold the result of the evaluation of

If `type` is

, the result is defined to be . If  is the name of an array that has been dimensioned

(either explicitly or implicitly through initialization) and is not a formal parameter or undimensioned

 array,

 gives the number of bytes required to store the elements in .

If  is the name of a class, then

 gives the size of the data structure needed to hold an

instance of .

The type of integer produced by the

 operator is

, which is defined in the standard

header file

.

If  is a variable-length array, the

 operator is evaluated at runtime; otherwise  is evaluated

at compile time and the result can be used in constant expressions (see Section 5.2).

**5.12 Comma Operator**

Given that

are expressions

then the expression

causes  to be evaluated and then  to be evaluated; the type and value of the expression is that

of

**5.13 Basic Operations with Arrays**

Given that

is declared as an array of  elements

is an expression of any integer data type

is an expression

then the expression

references the first element of

references the last element of

references element number  of

stores the value of  into

In each case, the type of the result is the type of the elements contained in . See Section 5.15 for a

summary of operations with pointers and arrays.

**5.14 Basic Operations with Structures****1**

1. _Also applies to unions._

Given that

is a modifiable lvalue expression of type

```
s
```

is an expression of type

```
s
```

is the name of one of the members of the structure `s`

is an expression

then the expression

references the entire structure and is of type

```
s
```

references the member  of the structure  and is of the type declared for the member

assigns  to the member  of  and is of the type declared for the member

assigns  to  and is of type

```
s
```

calls the function , passing contents of the structure  as the argument; inside , the formal

parameter must be declared to be of type

```
s
```

returns the structure

 the return type declared for the function must be

```
s
```

**5.15 Basic Operations with Pointers**

Given that

is an

 expression of type `t`

is a modifiable lvalue expression of type “pointer to `t`”

is an expression

then the expression

produces a pointer to  and has type “pointer to `t`”

sets

 pointing to  and has type “pointer to `t`”

assigns the null pointer to

tests to see if

 is null

references the value pointed to by

 and has type `t`

stores the value of  into the location pointed to by

 and has type `t`

**Pointers to Arrays**

Given that

is an array of elements of type `t`

is a modifiable lvalue expression of type “pointer to `t`” that points to an element in

is an

 expression of type “pointer to `t`” that points to an element in , or to one past the

last element in

is an expression

is an integral expression

then the expression

,

,

produces a pointer to the first element

produces a pointer to element number  of  and has type “pointer to `t`”

references the element of  that

 points to and has type `t`

stores the value of  in the element pointed to by

, and has type `t`

sets

 pointing to the next element of , no matter what type of elements are contained in

and has type “pointer to `t`”

sets

 pointing to the previous element of , no matter what type of elements are contained in

, and has type “pointer to `t`”

increments

 and then references the value in  that

 points to, and has type `t`

references the value in  that

 points to before incrementing

 and has type `t`

produces a pointer that points  elements further into  than

 and has type “pointer to `t`”

produces a pointer to  that points  elements previous to that pointed to by

 and has type

“pointer to `t`”

stores the value of  in the element pointed to by

 and has type `t`

tests if

 is pointing to an earlier element in  than is

 and has type

 (any relational

operators can be used to compare two pointers)

produces the number of elements in  contained between the pointers

 and

 (assuming

that

 points to an element further in  than

) and has integer type

produces a pointer to element number  of , has type “pointer to `t`,” and is in all ways

equivalent to the expression

references element number  of , has type `t`, and is in all ways equivalent to the expression

The actual type of the integer produced by subtracting two pointers is specified by

,

which is defined in the standard header file

.

**Pointers to Structures****2**

2. _Also applies to unions._

Given that

is an

 expression of type

```
s
```

is a modifiable lvalue expression of type “pointer to

`s`”

is the name of a member of the structure `s` and is of type `t`

is an expression

then the expression

produces a pointer to  and is of type “pointer to

`s`”

sets

 pointing to  and is of type “pointer to

`s`”

references member  of the structure pointed to by

 and is of type `t`

also references this member and is in all ways equivalent to the expression

stores the value of  into the member  of the structure pointed to by

 and is of type `t`

**5.16 Compound Literals**

A compound literal is a type name enclosed in parentheses followed by an initialization list. It creates

an unnamed value of the specified type, which has scope limited to the block in which it is created, or

global scope if defined outside of any block. In the latter case, the initializers must all be constant

expressions.

As an example,

**Click here to view code image**

is an expression that produces a structure of type

 with the specified initial values.

This can be assigned to another

 structure, as in

**Click here to view code image**

or passed to a function expecting an argument of

, as in

**Click here to view code image**

Types other than structures can be defined as well, for example, if

 is of type

, the

statement

**Click here to view code image**

(which can appear anywhere in the program) sets

 pointing to an array of 100 integers,

whose three elements are initialized as specified.

If the size of the array is not specified, it is determined by the initializer list.

**5.17 Conversion of Basic Data Types**

The C language converts operands in arithmetic expressions in a predefined order, known as the

_usual arithmetic conversions_.

**Step 1.** If either operand is of type

, the other is converted to

,

and that is the type of the result.

**Step 2.** If either operand is of type

, the other is converted to

, and that is the

type of the result.

**Step 3.** If either operand is of type

, the other is converted to

, and that is the type

of the result.

**Step 4.** If either operand is of type

,

,

,

 bit field, or of an

enumerated data type, it is converted to

, if an

 can fully represent its range of

values; otherwise, it is converted to

. If both operands are of the same

type, that is the type of the result.

**Step 5.** If both operands are signed or both are unsigned, the smaller integer type is converted to

the larger integer type, and that is the type of the result.

**Step 6.** If the unsigned operand is equal in size or larger than the signed operand, then the signed

operand is converted to the type of the unsigned operand, and that is the type of the result.

**Step 7.** If the signed operand can represent all of the values in the unsigned operand, the latter is

converted to the type of the former if it can fully represent its range of values, and that is the

type of the result.

**Step 8.** If this step is reached, both operands are converted to the unsigned type corresponding to

the type of the signed type.

Step 4 is known more formally as _integral promotion_.

Conversion of operands is well behaved in most situations, although the following points should be

noted:

**1.** Conversion of a

 to an

 might involve sign extension on some machines, unless the

 is declared as

.

**2.** Conversion of a signed integer to a longer integer results in extension of the sign to the left;

conversion of an unsigned integer to a longer integer results in zero fill to the left.

**3.** Conversion of any value to a

 results in  if the value is zero and  otherwise.

**4.** Conversion of a longer integer to a shorter one results in truncation of the integer on the left.

**5.** Conversion of a floating-point value to an integer results in truncation of the decimal portion of

the value. If the integer is not large enough to contain the converted floating-point value, the

result is not defined, as is the result of converting a negative floating-point value to an unsigned

integer.

**6.** Conversion of a longer floating-point value to a shorter one might or might not result in

rounding before the truncation occurs.

**6.0 Storage Classes and Scope**

The term _storage class_ refers to the manner in which memory is allocated by the compiler in the case

of variables and to the scope of a particular function definition. Storage classes are

,

,

, and

. A storage class can be omitted in a declaration and a default storage class

is assigned, as discussed later in this chapter.

The term _scope_ refers to the extent of the meaning of a particular identifier within a program. An

identifier defined outside any function or statement block (herein referred to as a _BLOCK_) can be

referenced anywhere subsequent in the file. Identifiers defined within a BLOCK are local to that

BLOCK and can locally redefine an identifier defined outside it. Label names are known throughout

the BLOCK, as are formal parameter names. Labels, instance variables, structure and structure

member names, union and union member names, and enumerated type names do not have to be distinct

from each other or from variable or function names. However, enumeration identifiers _do_ have to be

distinct from variable names and from other enumeration identifiers defined within the same scope.

**6.1 Functions**

If a storage class is specified when a function is defined, it must be either

 or

.

Functions that are declared as

 can only be referenced from within the same file that contains

the function. Functions that are specified as

 (or that have no class specified) can be called

by functions from other files.

**6.2 Variables**

Table A.6 summarizes the various storage classes that can be used in declaring variables as well as

their scope and methods of initialization.

**Table A.6**** Variables: Summary of Storage Classes, Scope, and Initialization**

**7.0 Functions**

This section summarizes the syntax and operation of functions.

**7.1 Function Definition**

The general format for declaring a function definition is as follows:

**Click here to view code image**

The function called `name` is defined, which returns a value of type `returnType` and has formal

parameters `param1`, `param2,...``param1` is declared to be of type `type1`, `param2` is

declared to be of type `type2`, and so on.

Local variables are typically declared at the beginning of the function, but that’s not required. They

can be declared anywhere, in which case their access is limited to statements appearing after their

declaration in the function.

If the function does not return a value, `returnType` is specified as

.

If just

 is specified inside the parentheses, the function takes no arguments. If

 is used as the

last (or only) parameter in the list, the function takes a variable number of arguments, as in

**Click here to view code image**

Declarations for single-dimensional array arguments do not have to specify the number of elements in

the array. For multidimensional arrays, the size of each dimension except the first must be specified.

See Section 8.9 for a discussion of the

 statement.

The keyword

 can be placed in front of a function definition as a hint to the compiler. Some

compilers replace the function call with the actual code for the function itself, thus providing for

faster execution. An example is

**7.2 Function Call**

The general format for declaring a function call is as follows:

The function called `name` is called and the values `arg1``arg2`, ... are passed as arguments to the

function. If the function takes no arguments, just the open and closed parentheses are specified (as in

).

If you are calling a function that is defined after the call, or in another file, you should include a

_prototype declaration_ for the function, which has the following general format:

**Click here to view code image**

This tells the compiler the function’s return type, the number of arguments it takes, and the type of

each argument. As an example, the line

**Click here to view code image**

declares

 to be a function that returns a

 and that takes two arguments, the first

a

 and the second an

. The argument names inside the parentheses are actually dummy

names and can be omitted if desired, so

**Click here to view code image**

works just as well.

If the compiler has previously encountered the function definition or a prototype declaration for the

function, the type of each argument is automatically converted (where possible) to match the type

expected by the function when the function is called.

If neither the function’s definition nor a prototype declaration has been encountered, the compiler

assumes the function returns a value of type

, automatically converts all

 arguments to type

, and performs integral promotion on any integer arguments as outlined in Section 5.17.

Other function arguments are passed without conversion.

Functions that take a variable number of arguments must be declared as such. Otherwise, the compiler

is at liberty to assume the function takes a fixed number of arguments based upon the number actually

used in the call.

A function whose return type is declared as

 causes the compiler to flag any calls to that

function that try to make use of a returned value.

All arguments to a function are passed by value; therefore, their values cannot be changed by the

function. If a pointer is passed to a function, the function _can_ change values referenced by the pointer,

but it still cannot change the value of the pointer variable itself.

**7.3 Function Pointers**

A function name, without a following set of parentheses, produces a pointer to that function. The

address operator can also be applied to a function name to produce a pointer to it.

If

 is a pointer to a function, the corresponding function can be called either by writing

or

If the function takes arguments, they can be listed inside the parentheses.

**8.0 Statements**

A program statement is any valid expression (usually an assignment or function call) that is

immediately followed by a semicolon, or it is one of the special statements described in the following

sections. A _label_ can optionally precede any statement, and consists of an identifier followed

immediately by a colon (see Section 8.6).

**8.1 Compound Statements**

Program statements that are contained within a pair of braces are known collectively as a _compound_

statement or _block_ and can appear anywhere in the program that a single statement is permitted. A

block can have its own set of variable declarations, which override any similarly named variables

defined outside the block. The scope of such local variables is the block in which they are defined.

**8.2 The **`break`** Statement**

The general format for declaring a

 statement is as follows:

Execution of a

 statement from within a

,

,

, or

 statement causes

execution of that statement to be immediately terminated. Execution continues with the statement that

immediately follows the loop or switch.

**8.3 The **`continue`** Statement**

The general format for declaring the

 statement is as follows:

Execution of the

 statement from within a loop causes any statements that follow the

 in the loop to be skipped. Execution of the loop otherwise continues as normal.

**8.4 The **`do`** Statement**

The general format for declaring the

 statement is as follows:

```
programStatement
expression
```

`programStatement` is executed as long as `expression` evaluates as nonzero. Note that,

because `expression` is evaluated each time _after_ the execution of `programStatement` it is

guaranteed that `programStatement` will be executed at least once.

**8.5 The **`for`** Statement**

The general format for declaring the

 statement is as follows:

**Click here to view code image**

```
expression_1
expression_2
expression_3
programStatement
```

`expression_1` is evaluated once when execution of the loop begins. Next, `expression_2` is

evaluated. If its value is nonzero, `programStatement` is executed and then `expression_3` is

evaluated. Execution of `programStatement` and the subsequent evaluation of `expression_3`

continues as long as the value of `expression_2` is nonzero. Note that, because `expression_2`

is evaluated each time before `programStatement` is executed, `programStatement` might

never be executed if the value of `expression_2` is  when the loop is first entered.

Variables local to the

 loop can be declared in `expression 1`. The scope of such variables is

the scope of the

 loop. For example,

**Click here to view code image**

declares the integer variable  and sets its initial value to  when the loop begins. The variable can

be accessed by any statements inside the loop, but is not accessible after the loop is terminated.

**8.6 The **`goto`** Statement**

The general format for declaring the

 statement is as follows:

```
identifier
```

Execution of the

 causes control to be sent directly to the statement labeled `identifier`. The

labeled statement must be located in the same function as the

.

**8.7 The **`if`** Statement**

One general format for declaring an

 statement is as follows:

```
expression
programStatement
```

If the result of evaluating `expression` is nonzero, `programStatement` is executed; otherwise,

it is skipped.

Another general format for declaring an

 statement is as follows:

```
expression
programStatement_1
programStatement_2
```

If the value of `expression` is nonzero, the `programStatement_1` is executed; otherwise,

`programStatement_2` is executed. If `programStatement_2` is another

 statement, an

 chain is effected:

```
expression_1
programStatement_1
expression_2
programStatement_2
programStatement_n
```

An

 clause is always associated with the last

 statement that does not contain an

.

Braces can be used to change this association if necessary.

**8.8 The **`null`** Statement**

The general format for declaring the

 statement is as follows:

Execution of a null statement has no effect and is used primarily to satisfy the requirement of a

program statement in a

,

, or

 loop. For example, in the following statement, which

copies a character string pointed to by

 to one pointed to by

:

the

 statement is used to satisfy the requirement that a program statement appear after the

looping expression of the

.

**8.9 The **`return`** Statement**

One general format for declaring the

 statement is as follows:

Execution of the

 statement causes program execution to be immediately returned to the

calling function. This format can only be used to return from a function that does not return a value.

If execution proceeds to the end of a function and a

 statement is not encountered, it returns

as if a

 statement of this form had been executed. Therefore, in such a case, no value is

returned.

A second general format for declaring the

 statement is as follows:

The value of `expression` is returned to the calling function. If the type of `expression` does not

agree with the return type declared in the function declaration, its value is automatically converted to

the declared type before it is returned.

**8.10 The **`switch`** Statement**

The general format for declaring a

 statement is as follows:

```
expression
constant_1
programStatement
programStatement
constant_2
programStatement
programStatement
constant_n
programStatement
programStatement
programStatement
programStatement
```

`expression` is evaluated and compared against the constant expression values `constant_1`,

`constant_2`, ..., `constant_n`. If the value of _expression_ matches one of these case values, the

program statements that immediately follow are executed. If no case value matches the value of

_expression_, the default case, if included, is executed. If the default case is not included, no statements

contained in the switch are executed.

The result of the evaluation of `expression` must be of integral type and no two cases can have the

same value. Omitting the

 statement from a particular case causes execution to continue into

the next case.

**8.11 The **`while`** Statement**

The general format for declaring the

 statement is as follows:

```
expression
programStatement
```

`programStatement` is executed as long as the value of `expression` is nonzero. Note that,

because `expression` is evaluated each time _before_ the execution of `programStatement`,

`programStatement` might never be executed.

**9.0 The Preprocessor**

The preprocessor analyzes the source file before the compiler properly sees the code. The

preprocessor does the following:

**1.** Replaces trigraph sequences (see Section 9.1) by their equivalents

**2.** Joins any lines that end with a backslash character () into a single line

**3.** Divides the program into a stream of tokens

**4.** Removes comments, replacing them with a single space

**5.** Processes preprocessor directives (see Section 9.2) and expands macros

**9.1 Trigraph Sequences**

To handle non-ASCII character sets, the three-character sequences (called _trigraphs_) listed in Table

A.7 are recognized and treated specially wherever they occur inside a program (as well as inside

character strings):

**Table A.7**** Trigraph Sequences**

**9.2 Preprocessor Directives**

All preprocessor directives begin with the character , which must be the first nonwhitespace

character on the line. The  can be optionally followed by one or more space or tab characters.

**9.2.1 The **`#define`** Directive**

The general format for declaring the

 directive is as follows:

```
name
text
```

This defines the identifier `name` to the preprocessor and associates with it whatever `text` appears

after the first blank space after `name` to the end of the line. Subsequent use of `name` in the program

causes `text` to be substituted directly into the program at that point.

Another general format for declaring the

 directive is as follows:

**Click here to view code image**

```
nameparam_1, param_2, ..., param_n
text
```

The macro `name` is defined to take arguments as specified by `param_1`, `param_2`, ..., `param_n`,

each of which is an identifier. Subsequent use of `name` in the program with an argument list causes

`text` to be substituted directly into the program at that point, with the arguments of the macro call

replacing all occurrences of the corresponding parameters inside `text`.

If the macro takes a variable number of arguments, three dots are used at the end of the argument list.

The remaining arguments in the list are collectively referenced in the macro definition by the special

identifier

. As an example, the following defines a macro called

 to

take a leading format string followed by a variable number of arguments:

**Click here to view code image**

Legitimate macro uses include

as well as

**Click here to view code image**

If a definition requires more than one line, each line to be continued must be ended with a backslash

character. After a name has been defined, it can be used subsequently anywhere in the file.

The  operator is permitted in

 directives that take arguments. It is followed by the name of

an argument to the macro. The preprocessor puts double quotation marks around the actual value

passed to the macro when it’s invoked. That is, it turns it into a character string. For example, the

definition

**Click here to view code image**

with the call

is expanded by the preprocessor into

**Click here to view code image**

or, equivalently,

**Click here to view code image**

The preprocessor puts a  character in front of any  or  characters when performing this

_stringizing_ operation. So, with the definition

the call

**Click here to view code image**

expands to

**Click here to view code image**

The

 operator is also allowed in

 directives that take arguments. It is preceded (or

followed) by the name of an argument to the macro. The preprocessor takes the value that is passed

when the macro is invoked and creates a single token from the argument to the macro and the token

that follows (or precedes) it. For example, the macro definition

**Click here to view code image**

with the call

produces

The definition

**Click here to view code image**

with the call

produces

after substitution and concatenation of the character strings.

Spaces are not required around the  and

 operators.

**9.2.2 The **`#error`** Directive**

The general format for declaring the

 directive is as follows:

```
text
```

The specified `text` is written as an error message by the preprocessor.

**9.2.3 The **`#if`** Directive**

One general format for declaring the

 directive is as follows:

The value of `constant_expression` is evaluated. If the result is nonzero, all program lines up

until the

 directive are processed; otherwise, they are automatically skipped and are not

processed by the preprocessor or by the compiler.

Another general format for declaring the

 directive is as follows:

```
constant_expression_1
constant_expression_2
constant_expression_n
```

If `constant_expression_1` is nonzero, all program lines up until the

 are processed,

and the remaining lines up to the

 are skipped. Otherwise, if `constant_expression_2`

is nonzero, all program lines up until the next

 are processed, and the remaining lines up to the

 are skipped. If none of the constant expressions evaluates to nonzero, the lines after the

 (if included) are processed.

The special operator

 can be used as part of the constant expression, so

causes the code between the

 and

 to be processed if the identifier

 has been

previously defined (see Section 9.2.4). The parentheses are not necessary around the identifier, so

works just as well.

**9.2.4 The **`#ifdef`** Directive**

The general format for declaring the

 directive is as follows:

```
identifier
```

If the value of `identifier` has been previously defined (either through a

 or with the

command-line option when the program was compiled), all program lines up until the

 are

processed; otherwise, they are skipped. As with the

 directive,

 and

 directives

can be used with a

 directive.

**9.2.5 The **`#ifndef`** Directive**

The general format for declaring the

 directive is as follows:

If the value of `identifier` has not been previously defined, all program lines up until the

are processed; otherwise, they are skipped. As with the

 directive,

 and

directives can be used with a

 directive.

**9.2.6 The **`#include`** Directive**

One general format for declaring the

 directive is as follows:

```
fileName
```

The preprocessor searches an implementation-defined directory or directories first for the file

`fileName`. Typically, the same directory that contains the source file is searched first. If the file is

not found there, a sequence of implementation-defined standard places is searched. After it is found,

the contents of the file is included in the program at the precise point that the

 directive

appears. Preprocessor directives contained within the included file are analyzed, and, therefore, an

included file can itself contain other

 directives.

Another general format for declaring the

 directive is as follows:

```
fileName
```

The preprocessor searches for the specified file only in the standard places. The action taken after the

file is found is otherwise identical to that described previously.

In either format, a previously defined name can be supplied and expansion occurs. So the following

sequence works:

**Click here to view code image**

**9.2.7 The **`#line`** Directive**

The general format for declaring the

 directive is as follows:

```
fileName
```

This directive causes the compiler to treat subsequent lines in the program as if the name of the

source file were `fileName`, and as if the line number of all subsequent lines began at `constant`.

If `fileName` is not specified, the filename specified by the last

 directive or the name of the

source file (if no filename was previously specified) is used.

The

 directive is primarily used to control the filename and line number that are displayed

whenever an error message is issued by the compiler.

**9.2.8 The **`#pragma`** Directive**

The general format for declaring the

 directive is as follows:

```
text
```

This causes the preprocessor to perform some implementation-defined action. For example,

might cause special loop optimization to be performed on a particular compiler. If this pragma is

encountered by a compiler that doesn’t recognize the

 pragma, it is ignored.

The special keyword

 is used after the

 for special meaning. Current supported

“switches” that can follow a

 are

,

, and

.

**9.2.9 The **`#undef`** Directive**

The general format for declaring the

 directive is as follows:

```
identifier
```

The specified `identifier` becomes undefined to the preprocessor. Subsequent

 or

 directives behave as if the identifier were never defined.

**9.2.10 The  Directive**

This is a null directive and is ignored by the preprocessor.

**9.3 Predefined Identifiers**

The identifiers listed in Table A.8 are defined by the preprocessor.

**Table A.8**** Predefined Preprocessor Identifiers**

## B. The Standard C Library

The standard C library contains a large selection of functions that might be called from a C program.

This section does not list all of these functions, but rather most of the more commonly used ones. For

a complete listing of all the functions that are available, consult the documentation that was included

with your compiler, or check one of the resources listed in Appendix E, “Resources.”

Among the routines not described in this appendix are ones for manipulating the date and time (such

as

,

, and

), performing nonlocal jumps (

 and

),

generating diagnostics (

), handling a variable number of arguments (

,

,

, and

), handling signals (

 and

), dealing with localization (as

defined in

), and dealing with wide character strings.

**Standard Header Files**

This section describes the contents of some standard header files:

,

,

,

, and

.

```
<stddef.h>
```

This header file contains some standard definitions, such as the following:

```
<limits.h>
```

This header file contains various implementation-defined limits for character and integer data types.

Certain minimum values are guaranteed by the ANSI standard. These are noted at the end of each

description inside parentheses.

```
<stdbool.h>
```

This header file contains definitions for working with Boolean variables (type

).

```
<float.h>
```

This header file defines various limits associated with floating-point arithmetic. Minimum magnitudes

are noted at the end of each description inside parentheses. Note that all of the definitions are not

listed here.

Similar definitions exist for

 and

 types. Just replace the leading

 with

 for

s, and with

 for

s. For example,

 gives the number

of digits of precision for a

, and

 gives it for a

.

You should also note that the header file

 is used to get information and have more control

over the floating-point environment. For example, there’s a function called

 that allows

you to specify the direction of rounding to a value as defined in

:

,

,

, or

. You also have the ability to clear, raise, or

test floating-point exceptions, using the

,

, and

 functions, respectively.

```
<stdint.h>
```

This header file defines various type definitions and constants that you can use to work with integers

in a more machine-independent fashion. For example, the

 can be used to

declare a signed integer variable of exactly 32 bits, without having to know the exact 32-bit integer

data type on the system on which the program is being compiled. Similarly,

 can

be used to declare an integer with a width of at least 32 bits. Other types of

s allow you to

select the fastest integer representations, for example. For more information, you can take a look at

the file on your system or consult your documentation.

A few other useful definitions from this header file are as follows:

**String Functions**

The following functions perform operations on character arrays. In the description of these routines,

`s`, `s1`, and `s2` represent pointers to null-terminated character arrays, `c` is an

, and `n` represents

an integer of type

 (defined in

). For the

 routines, `s1` and `s2` can

point to character arrays that aren’t null-terminated.

To use any of these functions, you should include the header file

 in your program:

```
s1, s2
```

Concatenates the character string `s2` to the end of `s1`, placing a null character at the end of the

final string. The function returns `s1`.

```
s, c
```

Searches the string `s` for the first occurrence of the character `c`. If it is found, a pointer to the

character is returned; otherwise, a null pointer is returned.

```
s1, s2
```

Compares strings `s1` and `s2` and returns a value less than zero if `s1` is less than `s2`, equal to

zero if `s1` is equal to `s2`, and greater than zero if `s1` is greater than `s2`.

```
s1, s2
```

Is like

, except `s1` and `s2` are pointers to strings represented in the current locale.

```
s1, s2
```

Copies the string `s2` to `s1`, returning `s1`.

```
n
```

Returns the error message associated with error number `n`.

```
s1, s2
```

Counts the maximum number of initial characters in `s1` that consist of any characters but those in

`s2`, returning the result.

```
s
```

Returns the number of characters in `s`, excluding the null character.

```
s1, s2, n
```

Copies `s2` to the _end_ of `s1` until either the null character is reached or `n` characters have been

copied, whichever occurs first. Returns `s1`.

```
s1, s2, n
```

Performs the same function as

, except that at most `n` characters from the strings are

compared.

```
s1, s2, n
```

Copies `s2` to `s1` until either the null character is reached or `n` characters have been copied,

whichever occurs first. Returns `s1`.

```
s, c
```

Searches the string `s` for the last occurrence of the character `c`. If found, a pointer to the character

in `s` is returned; otherwise, the null pointer is returned.

```
s1, s2
```

Locates the first occurrence of any character from `s2` inside `s1`, returning a pointer to it or the

null pointer if not found.

```
s1, s2
```

Counts the maximum number of initial characters in `s1` that consist only of characters from `s2`,

returning the result.

```
s1, s2
```

Searches the string `s1` for the first occurrence of the string `s2`. If found, a pointer to the start of

where `s2` is located inside `s1` is returned; otherwise, if `s2` is not located inside `s1`, the null

pointer is returned.

```
s1, s2
```

Breaks the string `s1` into tokens based on delimiter characters in `s2`. For the first call, `s1` is the

string being parsed and `s2` contains a list of characters that delimit the tokens. The function

places a null character in `s1` to mark the end of each token as it is found and returns a pointer to

the start of the token. On subsequent calls, `s1` should be a null pointer. When no more tokens

remain, a null pointer is returned.

```
s1, s2, n
```

Transforms up to `n` characters from the string `s2`, placing the result in `s1`. Two such transformed

strings from the current locale can then be compared with

.

**Memory Functions**

The following routines deal with arrays of characters. They are designed for efficient searching of

memory and for copying data from one area of memory to another. They require the header file

`<string.h>`:

In the description of these routines, `m1` and `m2` are of type

, `c` is an

 that gets converted

by the routine to an

, and `n` is an integer of type

.

```
m1, c, n
```

Searches `m1` for the first occurrence of `c`_,_ returning a pointer to it if found, or the null pointer, if

not found after examining `n` characters.

```
m1, m2, n
```

Compares the corresponding first `n` characters from `m1` and `m2`. Zero is returned if both arrays

are identical in their first `n` characters. If they’re not, the difference between the corresponding

characters from `m1` and `m2` that caused the first mismatch is returned. So, if the disagreeing

character from `m1` was less than the corresponding character from `m2`, a value less than zero is

returned; otherwise, a value greater than zero is returned.

```
m1, m2, n
```

Copies `n` characters from `m2` to `m1`, returning `m1`.

```
m1, m2, n
```

Is like

, but is guaranteed to work even if `m1` and `m2` overlap in memory.

```
m1, c, n
```

Sets the first `n` characters of `m1` to the value `c`.

 returns `m1`.

Note that these routines attach no special significance to null characters inside the arrays. They can be

used with arrays other than character arrays provided you cast the pointers accordingly to

.

So,  if

 and

 are each an array of 100

s, the call

**Click here to view code image**

copies all 100 integers from

 to

.

**Character Functions**

The following functions deal with single characters. To use them, you must include the file

 in your program:

Each of the functions that follow takes an

`c` as an argument and returns a TRUE value

(nonzero), if the test is satisfied, and a FALSE (zero) value otherwise.

The following two functions are provided for performing character translation:

```
c
```

Returns the lowercase equivalent of `c`. If `c` is not an uppercase letter, `c` itself is returned.

```
c
```

Returns the uppercase equivalent of `c`. If `c` is not a lowercase letter, `c` itself is returned.

**I/O Functions**

The following describes some of the more commonly used I/O functions from the C library. You

should include the header file

 at the front of any program that uses one of these

functions, using the following statement:

Included in this file are declarations for the I/O functions and definitions for the names

,

,

,

,

 (all constant values), and

.

In the descriptions that follow, `fileName`, `fileName1`, `fileName2`, `accessMode`, and

`format` are pointers to null-terminated strings, `buffer` is a pointer to a character array, `filePtr`

is of type “pointer to

,” `n` and `size` are positive integer values of type

, and `i` and `c`

are of type

.

```
filePtr
```

Clears the end of file and error indicators associated with the file identified by `filePtr`.

```
filePtr
```

Closes the file identified by `filePtr` and returns zero if the close is successful, or returns

if an error occurs.

```
filePtr
```

Returns nonzero if the identified file has reached the end of the file and returns zero otherwise.

```
filePtr
```

Checks for an error condition on the indicated file and returns zero if an error exists, and returns

nonzero otherwise.

```
filePtr
```

Flushes (writes) any data from internal buffers to the indicated file, returning zero on success and

the value

 if an error occurs.

```
filePtr
```

Returns the next character from the file identified by `filePtr`, or the value

 if an end-of-

file condition occurs. (Remember that this function returns an

.)

```
filePtr
fpos
```

Gets the current file position for the file associated with `filePtr`, storing it into the

(defined in

) variable pointed to by `fpos`.

 returns zero on success, and

returns nonzero on failure. See also the

 function.

**Click here to view code image**

```
buffer
i, filePtr
```

Reads characters from the indicated file, until either `i` − 1 characters are read or a newline

character is read, whichever occurs first. Characters that are read are stored into the character

array pointed to by `buffer`. If a newline character is read, it _will_ be stored in the array. If an

end of file is reached or an error occurs, the value

 is returned; otherwise, `buffer` is

returned.

**Click here to view code image**

```
fileName, accessMode
```

Opens the specified file with the indicated access mode. Valid modes are

 for reading,

 for

writing,

 for appending to the end of an existing file,

 for read/write access starting at the

beginning of an existing file,

 for read/write access (and the previous contents of the file, if it

exists, are lost), and

 for read/write access with all writes going to the end of the file. If the file

to be opened does not exist, it is created if the `accessMode` is write (

,

) or append (

,

). If a file is opened in append mode (

 or

), it is not possible to overwrite existing

data in the file.

On systems that distinguish binary from text files, the letter  must be appended to the access mode

(as in

) to open a binary file.

If the

 call is successful, a

 pointer is returned to be used to identify the file in

subsequent I/O operations; otherwise, a null pointer is returned.

**Click here to view code image**

```
filePtr, format, arg1, arg2, ..., argn
```

Writes the specified arguments to the file identified by `filePtr`, according to the format

specified by the character string `format`. Format characters are the same as for the

function (see Chapter 15, “Input and Output Operations in C”). The number of characters written

is returned. A negative return value indicates that an error occurred on output.

```
c, filePtr
```

Writes the value of `c` (converted to an

) to the file identified by `filePtr`,

returning `c` if the write is successful, and the value

 otherwise.

```
buffer, filePtr
```

Writes the characters in the array pointed to by `buffer` to the indicated file until the terminating

null character in `buffer` is reached. A newline character is _not_ automatically written to the file

by this function. On failure, the value

 is returned.

**Click here to view code image**

```
buffer, size, n, filePtr
```

Reads `n` items of data from the identified file into `buffer`. Each item of data is `size` bytes in

length. For example, the call

**Click here to view code image**

reads 80 characters from the file identified by

 and stores them into the array pointed

to by

. The function returns the number of data items successfully read.

**Click here to view code image**

```
fileName, accessMode, filePtr
```

Closes the file associated with `filePtr` and opens the file `fileName` with the specified

`accessMode` (see the

 function). The file that is opened is subsequently associated with

`filePtr`. If the

 call is successful, `filePtr` is returned; otherwise, a null pointer is

returned. The

 function is frequently used to reassign

,

, or

 in

the program. For example, the call

**Click here to view code image**

has the effect of reassigning

 to the file

, which is opened in read access

mode. Subsequent I/O operations performed with

 are performed with the file

, as if

 had been redirected to this file when the program was executed.

**Click here to view code image**

```
filePtr, format, arg1, arg2, ..., argn
```

Reads data items from the file identified by `filePtr`, according to the format specified by the

character string `format`. The values that are read are stored in the arguments specified after

`format`, each of which must be a pointer. The `format` characters that are allowed in

are the same as those for the

 function (see Chapter 15). The

 function returns the

number of items successfully read and assigned (excluding any

 assignments) or the value

if the end of file is reached before the first item is converted.

**Click here to view code image**

```
filePtr, offset, mode
```

Positions the indicated file to a point that is

 (a

) bytes from the beginning of the

file, from the current position in the file, or from the end of the file, depending upon the value of

`mode` (an integer). If `mode` equals

, positioning is relative to the beginning of the file. If

`mode` equals

, positioning is relative to the current position in the file. If `mode` equals

, positioning is relative to the end of the file.

,

, and

are defined in

.

On systems that distinguish between text and binary files,

 might not be supported for

binary files. For text files, either `offset` must be zero or must be a value returned from a prior call

to

. In the latter case, `mode` must be

.

If the

 call is unsuccessful, a nonzero value is returned.

```
filePtr, fpos
```

Sets the current file position for the file associated with `filePtr` to the value pointed to by

`fpos`, which is of type

 (defined in

). Returns zero on success, and

nonzero on failure. See also

.

```
filePtr
```

Returns the relative offset in bytes of the current position in the file identified by `filePtr`, or

−1L on error.

**Click here to view code image**

```
buffer, size, n, filePtr
```

Writes `n` items of data from `buffer` to the specified file. Each item of data is `size` bytes in

length. Returns the number of items successfully written.

```
filePtr
```

Reads and returns the next character from the indicated file. The value

 is returned if an error

occurs or if the end of the file is reached.

Reads and returns the next character from

. The value

 is returned upon error or end

of file.

```
buffer
```

Reads characters from

 into `buffer` until a newline character is read. The newline

character is _not_ stored in `buffer`, and the character string is terminated with a null character. If

an error occurs in performing the read, or if no characters are read, a null pointer is returned;

otherwise, `buffer` is returned. This function has been removed from the ANSI C11

specification, but you may see this function in older code, so it is good to know what the function

does.

```
message
```

Writes an explanation of the last error to

, preceded by the string pointed to by

`message`. For example, the code

**Click here to view code image**

produces an error message if the

 call fails, possibly giving more details to the user about

the reason for the failure.

**Click here to view code image**

```
format, arg1, arg2, ..., argn
```

Writes the specified arguments to

, according to the format specified by the character

string `format` (see Chapter 15). Returns the number of characters written.

```
c, filePtr
```

Writes the value of `c` as an

 to the indicated file. On success, `c` is returned;

otherwise

 is returned.

```
c
```

Writes the value of `c` as an

 to

, returning `c` on success and

 on

failure.

```
buffer
```

Writes the characters contained in

 to

 until a null character is encountered. A

newline character is automatically written as the last character (unlike the

 function). On

error,

 is returned.

```
fileName
```

Removes the specified file. A nonzero value is returned on failure.

**Click here to view code image**

```
fileName1, fileName2
```

Renames the file `fileName1` to `fileName2`, returning a nonzero result on failure.

```
filePtr
```

Resets the indicated file back to the beginning.

**Click here to view code image**

```
format, arg1, arg2, ..., argn
```

Reads items from

 according to the format specified by the string `format` (see Chapter

15). The arguments that follow `format` must all be pointers. The number of items successfully

read and assigned (excluding

 assignments) is returned by the function. The value

 is

returned if an end of file is encountered before any items have been converted.

Creates and opens a temporary binary file in write update mode (

); it returns

 if an

error occurs. The temporary file is automatically removed when the program terminates. (A

function called

 is also available for creating unique, temporary file names.)

```
c, filePtr
```

Effectively “puts back” a character to the indicated file. The character is not actually written to

the file but is placed in a buffer associated with the file. The next call to

 returns this

character. The

 function can only be called to “put back” one character to a file at a time;

that is, a read operation must be performed on the file before another call to

 can be

made. The function returns `c` if the character is successfully “put back”; otherwise, it returns the

value

.

**In-Memory Format Conversion Functions**

The functions

 and

 are provided for performing data conversion in memory.

These functions are analogous to the

 and

 functions, except a character

string replaces the

 pointer as the first argument. You should include the header file

 in your program when using these routines.

**Click here to view code image**

```
buffer, format, arg1, arg2, ..., argn
```

The specified arguments are converted according to the format specified by the character string

`format` (see Chapter 15) and are placed into the character array pointed to by `buffer`. A null

character is automatically placed at the end of the string inside `buffer`. The number of characters

placed into `buffer` is returned, excluding the terminating null. As an example, the code

**Click here to view code image**

results in the character string

 being stored in

.

**Click here to view code image**

```
buffer, format, arg1, arg2, ..., argn
```

The values as specified by the character string `format` are read from `buffer` and stored in the

corresponding pointer arguments that follow `format` (see Chapter 15). The number of items

successfully converted is returned by this function. As an example, the code

**Click here to view code image**

stores the string

 inside

, the integer value

 inside

, and the integer value

 inside

. The code

**Click here to view code image**

converts the first command-line argument (pointed to by

) to a floating-point number, and

checks the value returned by

 to see if a number was successfully read from

. (See

the routines described in the next section for other ways to convert strings to numbers.)

**String-to-Number Conversion**

The following routines convert character strings to numbers. To use any of the routines described

here, include the header file

 in your program:

In the descriptions that follow, `s` is a pointer to a null-terminated string, `end` is a pointer to a

character pointer, and `base` is an

.

All routines skip leading whitespace characters in the string and stop their scan upon encountering a

character that is invalid for the type of value being converted.

```
s
```

Converts the string pointed to by `s` into a floating-point number, returning the result.

```
s
```

Converts the string pointed to by `s` into an

, returning the result.

```
s
```

Converts the string pointed to by `s` into a

, returning the result.

```
s
```

Converts the string pointed to by `s` into a

, returning the result.

```
s, end
```

Converts `s` to

, returning the result. A pointer to the character that terminated the scan is

stored inside the character pointer pointed to by `end`, provided `end` is not a null pointer.

As an example, the code

**Click here to view code image**

has the effect of storing the value

 inside

. The character pointer variable

is set by

 to point to the character in

 that terminated the scan. In this case, it is

set pointing to the character

.

```
s, end
```

Is like

, except converts its argument to

.

**Click here to view code image**

```
s, end, base
```

Converts `s` to

, returning the result. `base` is an integer base number between 2 and 36,

inclusive. The integer is interpreted according to the specified base. If `base` is 0, the integer can be

expressed in either base 10, octal (leading ), or hexadecimal (leading

 or

). If `base` is 16, the

value can optionally be preceded by a leading

 or

.

A pointer to the character that terminated the scan is stored inside the character pointer pointed to by

`end`, provided `end` is not a null pointer.

```
s
end
```

Is like

, except converts its argument to

.

**Click here to view code image**

```
s, end, base
```

Is like

, except a

 is returned.

**Click here to view code image**

```
s, end, base
```

Converts `s` to

, returning the result. The remaining arguments are

interpreted as for

.

**Click here to view code image**

```
s, end, base
```

Converts `s` to

, returning the result. The remaining arguments

are interpreted as for

.

**Dynamic Memory Allocation Functions**

The following functions are available for allocating and freeing memory dynamically. For each of

these functions, `n` and `size` represent integers of type

, and `pointer` represents a

pointer. To use these functions, include the following line in your program:

```
n, size
```

Allocates contiguous space for `n` items of data, where each item is `size` bytes in length. The

allocated space is initially set to all zeroes. On success, a pointer to the allocated space is

returned; on failure, the null pointer is returned.

```
pointer
```

Returns a block of memory pointed to by `pointer` that was previously allocated by a

,

, or

 call.

```
size
```

Allocates contiguous space of `size` bytes, returning a pointer to the beginning of the allocated

block if successful, and the null pointer otherwise.

**Click here to view code image**

```
pointer, size
```

Changes the size of a previously allocated block to `size` bytes, returning a pointer to the new

block (which might have moved), or a null pointer if an error occurs.

**Math Functions**

The following list identifies the math functions. To use these routines, include the following statement

in your program:

The standard header file

 defines type-generic macros that can be used to call a

function from the math or complex math libraries without worrying about the argument type. For

example, you can use six different square root functions based upon the argument type and return type:

Instead of having to worry about all six functions, you can include

 instead of

 and

 and just use the “generic” version of the function under the name

. The corresponding macro defined in

 ensures that the correct function gets

called.

Returning to

, the following macros can be used to test specific properties of floating-

point values given as argument(s):

Classifies _x_ as NaN (

), infinite (

), normal (

), subnormal

(

), zero (

), or in some other implementation-defined category; each

 value is defined in

.

Does `x` represent a finite value?

Does `x` represent an infinite value?

Is `x``y`?

Is `x``≥``y`?

Is `x``≤``y`?

Is `x``y` or is `x``y`?

Is `x` a NaN (that is, not a number)?

Is `x` a normal value?

Are `x` and `y` unordered (for example, one or both might be NaNs)?

Is the sign of `x` negative?

In the list of functions that follows, `x`, `y`, and `z` are of type

, `r` is an angle expressed in

radians and is of type

, and `n` is an

.

For more information about how errors are reported by these functions, consult your documentation.

`x`1

1. _The math library contains_`float`_,_`double`_, and_`long double`_versions of the math functions that take and return_

`float`_,_`double`_, and_`long double`_values. The_`double`_versions are summarized here. The_`float`_versions have the_

_same name with an_`f`_on the end (e.g._`acosf`_). The_`long double`_versions have an_`l`_on the end instead (e.g._`acosl`_)._

Returns the arccosine of `x`_,_ as an angle expressed in radians in the range [0, π]. `x` is in the range [−1,

1].

```
x
```

Returns the hyperbolic arccosine of `x`_,_`≥ 1`.

```
x
```

Returns the arcsine of `x` as an angle expressed in radians in the range [−π/2, π/2]. `x` is in the

range [−1, 1].

```
x
```

Returns the hyperbolic arcsine of `x`.

```
x
```

Returns the arctangent of `x` as an angle expressed in radians in the range [−π/2, π/2].

```
x
```

Returns the hyperbolic arctangent of `x`, `|x| ≤ 1`.

```
y, x
```

Returns the arctangent of `y/x` as an angle expressed in radians in the range [−π, π].

```
x
```

Returns the smallest integer value greater than or equal to `x`. Note that the value is returned as a

.

```
x, y
```

Returns a value whose magnitude is that of `x` and whose sign is that of `y`.

```
r
```

Returns the cosine of `r`.

```
x
```

Returns the hyperbolic cosine of `x`.

```
x
```

Computes and returns the error function of `x`.

```
x
```

Computes and returns the complementary error function of `x`.

```
x
```

Returns x.

```
x
```

Returns x`−`

.

```
x
```

Returns the absolute value of `x`.

```
x, y
```

Returns `x``−``y` if `x``y`; otherwise, it returns 0.

```
x
```

Returns the largest integer value less than or equal to `x`. Note that the value is returned as a

.

```
x, y, z
```

Returns `x`

```
y
```

`z`.

```
x, y
```

Returns the maximum of `x` and `y`.

```
x, y
```

Returns the minimum of `x` and `y`.

```
x, y
```

Returns the floating-point remainder of dividing `x` by `y`. The sign of the result is that of `x`.

```
x, exp
```

Divides `x` into a normalized fraction and a power of two. Returns the fraction in the range [1/2,

1] and stores the exponent in the integer pointed to by `exp`. If `x` is zero, both the value returned

and the exponent stored are zero.

```
x, y
```

Returns the square root of the sum of `x`2`y`2.

```
x
```

Extracts the exponent of `x` as a signed integer.

```
x, n
```

Returns `x`

n.

Returns the natural logarithm of the absolute value of the gamma of `x`.

Returns the natural logarithm of `x`, `x``≥`

.

Returns the signed exponent of `x`.

```
x
```

Returns the natural logarithm of `x`

, `x``≥−`.

Returns

2 `x`, `x``≥`

.

Returns

10 ,

```
≥
```

.

```
x
```

Returns `x` rounded to the nearest

 integer.

```
x
```

Returns `x` rounded to the nearest

 integer.

```
x
```

Returns the value of `x` rounded to the nearest

. Halfway values are always

rounded away from zero (so 0.5 always rounds to 1).

```
x
```

Returns the value of `x` rounded to the nearest

. Halfway values are always rounded

away from zero (so 0.5 always rounds to 1).

```
x, ipart
```

Extracts the fractional and integral parts of `x`. The fractional part is returned and the integral part

is stored in the

 pointed to by `ipart`.

```
s
```

Returns a NaN, if possible, according to the content specified by the string pointed to by `s`.

```
x
```

Returns the nearest integer to `x` in floating-point format.

```
x, y
```

Returns the next representable value of `x` in the direction of `y`.

```
x, ly
```

Returns the next representable value of `x` in the direction of `y`. Similar to

, except in

this case the second argument is of type

.

```
x, y
```

Returns `x``y`. If `x` is less than zero, `y` must be an integer. If `x` is equal to zero, `y` must be greater

than zero.

```
x, y
```

Returns the remainder of `x` divided by `y`.

```
x, y, quo
```

Returns the remainder of `x` divided by `y`, storing the quotient into the integer pointed to by _quo_.

```
x
```

Returns the nearest integer to `x` in floating-point format. Might raise a floating-point exception if

the value of the result is not equal to the argument `x`.

```
x
```

Returns the value of `x` rounded to the nearest integer in floating-point format. Halfway values are

always rounded away from zero (so 0.5 always rounds to 1.0).

```
x, n
```

Returns `x`

n, where `n` is a

.

```
x, n
```

Returns `x`

n.

```
r
```

Returns the sine of `r`.

```
x
```

Returns the hyperbolic sine of `x`.

```
x
```

Returns the square root of `x`, `x``≥`

.

```
r
```

Returns the tangent of `r`.

```
x
```

Returns the hyperbolic tangent of `x`.

Returns the gamma of `x`.

```
x
```

Truncates the argument `x` to an integer value, returning the result as a

.

**Complex Arithmetic**

This header file

 defines various type definitions and functions for working with

complex numbers. Listed next are several macros that are defined in this file, followed by functions

for performing complex arithmetic.

In the list of functions that follows, `y` and `z` are of type

, `x` is of type

,

and `n` is an

.

```
z
```

2. _The complex math library contains_`float complex`_,_`double complex`_, and_`long double complex`_versions of_

_the functions that take and return_`float complex`_,_`double complex`_, and_`long double complex`_values. The_

`double complex`_versions are summarized here. The_`float complex`_versions have the same name with an_`f`_on the_

_end (e.g._`cacosf`_). The_`long double`_versions have an_`l`_on the end instead (e.g._`cacosl`_)._

Returns the complex absolute value of `z`.

```
z
```

Returns the complex arc cosine of `z`.

```
z
```

Returns the complex arc hyperbolic cosine of `z`.

```
z
```

Returns the phase angle of `z`.

```
z
```

Returns the complex arc sine of `z`.

```
z
```

Returns the complex arc hyperbolic sine of `z`.

```
z
```

Returns the complex arc tangent of `z`.

```
z
```

Returns the complex arc hyperbolic tangent of `z`.

```
z
```

Returns the complex cosine of `z`.

```
z
```

Returns the complex hyperbolic cosine of `z`.

```
z
```

Returns the complex natural exponential of `z`.

```
z
```

Returns the imaginary part of `z`.

```
z
```

Returns the complex natural logarithm of `z`.

```
z
```

Returns the complex conjugate of `z` (inverts the sign of its imaginary part).

```
y
z
```

Returns the complex power function _y_z.

```
z
```

Returns the projection of `z` onto the Riemann sphere.

```
z
```

Returns the real part of `z`.

```
z
```

Returns the complex sine of `z`.

```
z
```

Returns the complex hyperbolic sine of `z`.

```
z
```

Returns the complex square root of `z`.

```
z
```

Returns the complex tangent of `z`.

```
z
```

Returns the complex hyperbolic tangent of `z`.

**General Utility Functions**

Some routines from the library don’t fit neatly into any of the previous categories. To use these

routines, include the header file

.

```
n
```

Returns the absolute value of its

 argument `n`.

```
n
```

Terminates program execution, closing any open files and returning the exit status specified by its

 argument `n`.

 and

, defined in

, can be used to

return a success or failure exit status, respectively.

Other related routines in the library that you might want to refer to are

 and

.

```
s
```

Returns a pointer to the value of the environment variable pointed to by `s`, or a null pointer if the

variable doesn’t exist. This function operates in a system-dependent way.

As an example, under Unix, the code

could be used to get the value of the user’s

 variable, storing a pointer to it inside

.

```
l
```

Returns the absolute value of its

 argument `l`.

```
ll
```

Returns the absolute value of its

 argument `ll`.

**Click here to view code image**

```
arr, n, size, comp_fn
```

Sorts the data array pointed to by the

 pointer `arr`. There are `n` elements in the array, each

`size` bytes in length. `n` and `size` are of type

. The fourth argument is of type “pointer to

function that returns

 and that takes two

 pointers as arguments.”

 calls this function

whenever it needs to compare two elements in the array, passing it pointers to the elements to

compare. The function, which is user-supplied, is expected to compare the two elements and return a

value less than zero, equal to zero, or greater than zero if the first element is less than, equal to, or

greater than the second element, respectively.

Here is an example of how to use

 to sort an array of 1,000 integers called

:

**Click here to view code image**

Another routine called

, which is not described here, takes similar arguments to

 and performs a binary search of an ordered array of data.

Returns a random number in the range [0,

], where

 is defined in

 and has a minimum value of

. See also

.

```
seed
```

Seeds the random number generator to the

 value `seed`.

```
s
```

Gives the command contained in the character array pointed to by `s` to the system for execution,

returning a system-defined value. If `s` is the null pointer,

 returns a nonzero value if a

command processor is available to execute your commands.

As an example, under Unix, the call

**Click here to view code image**

causes the system to create a directory called

 (assuming you have the proper

permissions to do so).

## C. Compiling Programs with gcc

This appendix summarizes some of the more commonly used

 options. For information about all

command-line options, under Unix, type the command

. You can also visit the

 website,

http://gcc.gnu.org/onlinedocs, for complete online documentation.

This appendix summarizes the command-line options available in

, release 4.9, and does not

cover extensions added by other vendors.

**General Command Format**

The general format of the

 command is

**Click here to view code image**

Items enclosed in square brackets are optional.

Each file in the list is compiled by the

 compiler. Normally, this involves preprocessing,

compiling, assembling, and linking. Command-line options can be used to alter this sequence.

The suffix of each input file determines the way the file is interpreted. This can be overridden with

the

 command-line option (consult the

 documentation). Table C.1 contains a list of common

suffixes.

**Table C.1**** Common Source File Suffixes**

**Command-Line Options**

Table C.2 contains a list of common options used for compiling C programs.

**Table C.2**** Commonly Used**

**Options**

## D. Common Programming Mistakes

The following list summarizes some of the more common programming mistakes made in C. They are

not arranged in any particular order. Knowledge of these mistakes will hopefully help you avoid them

in your own programs.

**1.**_Misplacing a semicolon._

_Example_

In the previous statements, the value of  will always be set to 0 due to the misplaced

semicolon after the closing parenthesis. Remember, this semicolon is syntactically valid (it

represents the null statement), and, therefore, no error is produced by the compiler. This same

type of mistake is frequently made in

 and

 loops.

**2.**_Confusing the operator__with the operator_

.

This mistake is usually made inside an

,

, or

 statement.

_Example_

The preceding statement is perfectly valid and has the effect of assigning 2 to  and then

executing the

 call. The

 function will _always_ be called because the

value of the expression contained in the

 statement will always be nonzero. (Its value will be

2.)

**3.**_Omitting prototype declarations._

_Example_

If

 is defined later in the program, or in another file, and is not explicitly

declared otherwise, the compiler assumes that the function returns an

. Furthermore, the

compiler converts

 arguments to

, and

,

, and

 arguments

to

. No other conversion of arguments is done. Remember, it’s always safest to include a

prototype declaration for _all_ functions that you call (either explicitly yourself or implicitly by

including the correct header file in your program), even if they’re defined earlier.

**4.**_Confusing the precedences of the various operators._

_Examples_

**Click here to view code image**

In the first example, the value returned by

 is compared against the value

 first.

This is because the inequality test has higher precedence than the assignment operator. The

value that is therefore assigned to  is the TRUE/FALSE result of the test: 1 if the value

returned by

 is not equal to

, and 0 otherwise. In the second example, the integer

constant

 is compared against  first because the equality test has higher precedence than

any of the bitwise operators. The result of this test (0 or 1) is then ANDed with the value of .

**5.**_Confusing a character constant and a character string._

In the statement

a single character is assigned to

. In the statement

a pointer to the character string

 is assigned to

. Whereas, in the first case,

 is

normally declared to be a

 variable, in the second case, it should be declared to be of

type

.

**6.**_Using the wrong bounds for an array._

_Example_

Valid subscripts of an array range from 0 through the number of elements minus one. Therefore,

the preceding loop is incorrect because the last valid subscript of  is 99 and not 100. The

writer of this statement also probably intended to start with the first element of the array;

therefore,  should have been initially set to 0.

**7.**_Forgetting to reserve an extra location in an array for the terminating null character of a_

_string._

Remember to declare character arrays so that they are large enough to contain the terminating

null character. For example, the character string

 would require six locations in a

character array if you wanted to store a null at the end.

**8.**_Confusing the operator_

_with the operator__when referencing structure members._

Remember, the operator  is used for structure variables, whereas the operator

 is used for

structure _pointer_ variables. So, if  is a structure variable, the notation

 is used to

reference the member  of . On the other hand, if  is a pointer to a structure, the notation

 is used to reference the member  of the structure pointed to by .

**9.**_Omitting the ampersand before nonpointer variables in a_

_call._

_Example_

Remember that all arguments appearing after the format string in a

 call must be

pointers.

**10.**_Using a pointer variable before it’s initialized._

_Example_

You can only apply the indirection operator to a pointer variable _after_ you have set the variable

pointing somewhere. In this example,

 is never set pointing to anything, so the

assignment is not meaningful.

**11.**_Omitting the_

_statement at the end of a case in a_

_statement._

Remember that if a

 is not included at the end of a case, then execution continues into the

next case.

**12.**_Inserting a semicolon at the end of a preprocessor definition._

This usually happens because it becomes a matter of habit to end all statements with

semicolons. Remember that everything appearing to the right of the defined name in the

 statement gets directly substituted into the program. So the definition

leads to a syntax error if used in an expression such as

because the compiler will see this statement after preprocessing:

**13.**_Omitting parentheses around arguments in macro definitions._

_Example_

**Click here to view code image**

The preceding assignment statement would be incorrectly evaluated as

**14.**_Omitting a closing parenthesis or closing quotation marks on any statement._

_Example_

**Click here to view code image**

On the first line, the use of embedded parentheses to set apart each portion of the equation

makes for a more readable line of code, but there is always the possibility of missing a closing

parenthesis (or in some occasions, adding one too many). The second line also is missing a

closing quotation mark for the string being sent to the

 function. Both of these will

generate a compiler error, but sometimes the error will be identified as coming on a different

line, depending on whether the compiler uses a parenthesis or quotation mark on a subsequent

line to complete the expression, and therefore move the missing character to a place later in the

program.

**15.**_Failing to include the header file that includes the definition for a C-programming library_

_function being used in the program._

_Example_

If this program does not

 the

 file, this will generate an error that

 is undefined.

**16.**_Leaving a blank space between the name of a macro and its argument list in the_

_statement._

_Example_

**Click here to view code image**

This definition is incorrect, as the preprocessor considers the first blank space after the defined

name as the start of the definition for that name. In this case, the statement

gets expanded by the preprocessor into

**Click here to view code image**

which is obviously not what is intended.

**17.**_Using an expression that has side effects in a macro call._

_Example_

**Click here to view code image**

The invocation of the

 macro causes  to be incremented _twice_ because this statement

is expanded by the preprocessor to

## E. Resources

This appendix contains a selective list of resources you can turn to for more information. Some of the

information might be online at a website or available from a book.

**The C Programming Language**

The C language has been around for more than 40 years now, so there’s certainly no dearth of

information on the subject. The following is just the tip of the iceberg.

**Books**

Kernighan, Brian W., and Dennis M. Ritchie. _The C Programming Language, 2nd Ed._ Englewood-

Cliffs, NJ: Prentice Hall, Inc., 1988.

This has always been the bible as far as a reference for the language goes. It was the first book ever

written about C, cowritten by Dennis Ritchie, who created the language. Despite being more than 25

years old, the second edition is the most recent edition, and it still is considered an indispensable

reference.

Harbison, Samuel P. III, and Guy L. Steele Jr. _C: A Reference Manual, 5th Ed._ Englewood-Cliffs,

NJ: Prentice Hall, Inc., 2002.

Another excellent reference book for C programmers.

Plauger, P. J. _The Standard C Library_. Englewood-Cliffs, NJ: Prentice Hall, Inc., 1992.

This book covers the standard C library, but as you can see from the publication date, does not cover

any of the ANSI C99 additions (such as the complex math library).

**Websites**

www.ansi.org

This is the ANSI website. You can purchase the official ANSI C specification here. Type 9899:2011

into the search window to locate the ANSI C11 specifications.

www.opengroup.org/onlinepubs/007904975/idx/index.html

This is a great online reference source for library functions (there are also non-ANSI C functions

here).

**Newsgroup**

comp.lang.c

This is a newsgroup devoted to the C programming language. You can ask questions here and help

other people out as well—after you gain more experience. It’s also useful just to observe the

discussions. A good way to get access to this newsgroup is through http://groups.google.com.

**C Compilers and Integrated Development Environments**

Following is a list of websites where you can download and/or purchase C compilers and integrated

development environments (IDEs), as well as obtain online documentation.

**gcc**

http://gcc.gnu.org/

The C compiler developed by the Free Software Foundation (FSF) is called

. You can download

a C compiler for no charge from this website.

**MinGW**

www.mingw.org

If you want to get started writing C programs in a Windows environment, you can get a GNU

compiler from this website. Also consider downloading MSYS as an easy-to-use shell environment

in which to work.

**CygWin**

www.cygwin.com

CygWin provides a Linux-like environment that runs under Windows. This development environment

is available at no charge.

**Visual Studio**

http://msdn.microsoft.com/vstudio

Visual Studio is the Microsoft IDE that allows you to develop applications in a variety of different

programming languages.

**CodeWarrior**

www.freescale.com/webapp/sps/site/homepage.jsp?code=CW_HOME

Originally offered by Metrowerks, but now from a company called Freescale, CodeWarrior offers

professional IDE tools that run on a variety of operating systems, including Linux, Mac OS X,

Solaris, and Windows.

**Code::Blocks**

www.codeblocks.org

Code::Blocks is a free IDE in which you can develop C, C++, and Fortran applications on a variety

of platforms, including Windows, Linux, and Mac.

**Miscellaneous**

The following sections include resources for learning more about object-oriented programming and

development tools.

**Object-Oriented Programming**

Budd, Timothy. _The Introduction to Object-Oriented Programming_ (3rd Edition). Boston: Addison-

Wesley Publishing Company, 2001.

This is considered a classic text that introduces object-oriented programming.

**The C++ Language**

Prata, Stephen. _C++ Primer Plus (6th Edition)_. Indianapolis: Addison-Wesley, 2011.

Stephen’s tutorials have been well received. This one covers the C++ language.

Stroustrup, Bjarne. _The C++ Programming Language (4th Edition)_. Boston: Addison-Wesley

Professional, 2013.

This is a recent update to the classic text on the language written by its inventor.

**The C# Language**

Petzold, Charles.  _Programming in the Key of C#_. Redmond, WA: Microsoft Press, 2003.

This book has received recognition as a good book for beginners on C#.

Liberty, Jesse. _Programming C# 3.0,_. Cambridge, MA: O’Reilly & Associates, 2008.

A good introduction to C# for more experienced programmers.

Albahari, Joseph and Ben Albahari. _C# 5.0 in a Nutshell: The Definitive Reference._ Sebastopol,

CA: 2012.

An excellent reference, particularly after you know the basics of the language.

**The Objective-C Language**

Kochan, Stephen.  _Programming in Objective-C (Sixth Edition)_. Indianapolis: Sams Publishing,

2013.

Written by yours truly, it provides an introduction to the Objective-C language without assuming prior

C or object-oriented programming experience. This edition covers OS X Mavericks and iOS 7. A

new edition of the book, expected to be available in late 2014 or early 2015, will cover Apple’s new

Swift programming language.

https://developer.apple.com/library/mac/documentation/Cocoa/Conceptual/ProgrammingWithObjective

While not a book per se, this online document is the official Apple introduction to how to program

with the Objective-C language. It demonstrates many of the features of the language and provides

examples of their use.

**Development Tools**

www.gnu.org/manual/manual.html

Here, you’ll find a plethora of useful manuals, including ones on

,

,

, and other Unix

command-line tools as well.

## Index

**Numbers**

**4 × 5 matrices, ****113****-****114**

**Symbols**

**# preprocessor directive, ****470**

**## operator, ****310****-****311**

**#define preprocessor directive, ****465****-****467**

**#define statement**

## operator, 310-311

preprocessor, 297-311

program extendibility, 301-302

program portability, 302-303

**#elif preprocessor statement, ****316****-****317**

**#else preprocessor statement, ****315**

**#endif preprocessor statement, ****316**

**#error preprocessor directive, ****467**

**#if preprocessor directive, ****467****-****468**

**#if preprocessor statement, ****316****-****317**

**#ifdef preprocessor directive, ****468**

**#ifdef preprocessor statement, ****314****-****316**

**#ifndef preprocessor directive, ****468**

**#ifndef preprocessor statement, ****314****-****316**

**#include preprocessor directive, ****468****-****469**

**#include preprocessor statement, ****311****-****314**

**#line preprocessor directive, ****469**

**#pragma preprocessor directive, ****469**

**#undef preprocessor directive, ****469****-****470**

**#undef preprocessor statement, ****317**

**A**

**absolute values, integers, calculating, ****66****, ****128****-****130**

**absoluteValue() function, ****128****-****134**

**addEntry() function, ****388**

**Albahari, Joseph and Ben, ****508**

**algorithms, ****5**

**aligning output, ****50****-****51**

**alphabetic() function, ****210**

**AND bitwise operator, ****279****-****281**

**ANSI.org, ****506**

**ar command (Unix), ****343****-****344**

**arguments**

command-line, 380-384

functions, 123-124

checking, 133-137

declaring type, 133-135

**arithmetic, integer, ****33****-****39**

**arithmetic expressions, ****21****, ****30****-****39**

**arithmetic operators, ****31****, ****446****-****447**

**arrays, ****95****-****96**

base conversions, 109-111

basic operations, 451

character, 108-113, 194-196

character strings, 218-226

defining, 96-106

finding minimum value in, 138-141

functions, 137-151

changing elements in, 141-143

generating Fibonacci numbers, 103-104

illustrating, 186-187

initializing, 106-108

multidimensional, 113-115, 436-437

multidirectional, 146-151

pointers, 258-270, 453-454

prime numbers, generating, 104-106

setting, gdb (GNU Debugger), 407-408

single-dimensional, 435

sorting, 143

structures, 180-181, 185-186

using elements as counters, 100-103

variable-length, 115-117, 436

**arraySum() function, ****262****-****264**

**ascending order, arrays, sorting into, ****144****-****145**

**assembly language program, ****9**

**assignment operators, ****39****, ****449**

changing array elements in functions, 141-143

**atoi() function, ****393**

**auto variable, ****456**

**automatic local variables, ****124****-****126****, ****155****-****158**

**B**

**base conversions, arrays, ****109****-****111**

**BASIC programming language, ****10**

**bits, ****277****-****278**

fields, 291-295

operators, 278-291

Exclusive-OR, 282-283

left shift, 285-288

ones complement, 283-285

right shift, 286-288

rotating, 288-291

**bitwise operators, ****448**

AND, 279-281

Inclusive-OR, 281-282

**_Bool data type, ****21****, ****24****-****28****, ****433**

**Boolean variables, ****86****-****90**

**break statement, ****62****, ****460**

**breakpoints, listing and deleting, gdb (GNU Debugger), ****406**

**Budd, Timothy, ****507**

**building programs, ****9**

**bytes, ****277****-****278**

**C**

**_C: A Reference Manual_****, ****505**

**_C Programming Language, The_****, ****505**

**_C# 5.0 in a Nutshell: The Definitive Reference_****, ****508**

**_C++ Primer Plus_****, ****507**

**_C++ Programming Language, The_****, ****507**

**calculateTriangularNumber() function, ****124****-****125**

**calculating**

absolute values, integers, 66, 128-130

square roots, 130-133

**calling functions, ****121****-****122****, ****130****-****137****, ****459**

gdb (GNU Debugger), 407-408

**cc command, ****7****, ****12**

**char *fgets (buffer, i, filePtr) function, ****478**

**char *getenv (s) function, ****493**

**char *gets (buffer) function, ****480**

**char *strcat (s1, s2) function, ****474**

**char *strchr (s, c) function, ****474**

**char *strcoll (s1, s2) function, ****474**

**char *strcpy (s1, s2) function, ****474**

**char *strerror (n) function, ****474**

**char *strncat (s1, s2, n) function, ****474**

**char *strncpy (s1, s2, n) function, ****475**

**char *strpbrk (s1, s2) function, ****475**

**char *strrchr (s, c) function, ****475**

**char *strstr (s1, s2) function, ****475**

**char *strtok (s1, s2) function, ****475**

**char data type, ****21****, ****28****, ****433**

**char variable, ****24**

**character arrays, ****108****-****113**

**character constants, ****430****-****431**

**character functions, ****476****-****477**

**character I/O (input/output), ****346**

**character strings, ****16****, ****193****-****194**

arrays, 194-196, 218-226

character operations, 226-229

concatenating, 200-201

concatenation, 431-432

constants, 431-432

pointers, 266-267

strings, 217-218

counting characters in, 198-199

displaying, 199-202

escape characters, 215-217

initializing, 199-202

inputting, 204-206

null string, 211-214

pointers, 264-266

reading, 205

single-character input, 206-211

structures, 218-226

testing for equality, 202-204

variable-length, 197-214

**characters, diagraphs, ****427**

**classes, storage, ****456**

**closing files, fclose() function, ****365****-****367**

**code. ****_See also_****programs**

**Code::Blocks IDE, ****507**

**CodeWarrior, ****507**

**comma operator, ****378****, ****451**

**command-line arguments, ****380****-****384**

**commands**

cc, 7, 12

gcc, 495, 7, 506

command-line options, 496-497

compiling programs, 495-497

general format, 495

gdb (GNU Debugger), 410-411

Unix, 343-344

**comments, ****17****-****19****, ****429**

compilers, 6

gcc command, 495-497

errors, 8-9

**common mistakes, programming, ****499****-****503**

**communication, between modules, ****334****-****340**

**compilers, ****6****-****7****, ****506****-****507**

**compiling**

debug code, 393-394

multiple source files from command line, 332-334

programs, 7-10, 11-12

conditional compilation, 314-317

gcc command, 495-497

**_Complex data type, ****40**

**compound literals, ****454****-****455**

initializing structures, 178-179

**compound relational tests, if statements, ****72****-****74**

**compound statements, ****460**

**computers**

instruction set, 5

operating systems, 6-7

**concat() function, ****197****-****201**

**concatenating character strings, ****197****-****201****, ****431****-****432**

**conditional compilation, preprocessor, ****314****-****317**

**conditional operators, ****90****-****92****, ****449****-****450**

**const keyword, ****442**

pointers, 251-252

**const variable, ****111****-****113**

**constant expressions, ****445****-****446**

**constants, ****21****-****28**

character, 217-218, 430-431

character string, 431-432

pointers, 266-267

defined names, #define statement, 297-311

enumeration, 432

floating-point, 430

integer, 22, 429-430

wide character, 431

**continue statement, ****62****-****63****, ****460**

**conversion characters**

printf() function, 348

scanf() function, 353

**conversion modifiers, scanf() function, ****353**

**conversions**

data type, 319, 325-328

floating-point, 36-38

integer-point, 36-38

**convertNumber() function, ****152****-****154**

**copying files, ****365****-****366**

**copyString() function, ****264****-****266****, ****269****-****270**

**counters, arrays, using elements as, ****100****-****103**

**countWords() function, ****210****-****211**

**Cox, Brad, ****417**

**cvs utility, ****343**

**CygWin, ****506**

**D**

**data, formatting**

printf() function, 346-353

scanf() function, 353-358

**data types, ****21****-****28****, ****433****-****434**

_Bool, 24-26, 433

char, 24, 433

_Complex, 40

conversions, 319, 325-328, 455-456

derived, 435-440

double, 23, 433

double_Complex, 433

enumerated, 319, 441

extending data types, 319-323

extending, 319

data type conversions, 325-328

enumerated data types, 322

typedef statement, 323-325

float, 23, 433

float_Complex, 433

_Imaginary, 40

int, 433

long double, 433

long double_Complex, 433

long int, 433

short int, 433

specifiers, 26-28

type definitions, 319

unsigned char, 433

unsigned int, 433

void, 433

**dates, storing, structures, ****164****-****169**

**debug code, compiling in, ****393****-****394**

**DEBUG macro, ****395****-****396**

**debugging programs, ****391**

gdb (GNU Debugger), 397-411

preprocessor, 391-397

**declarations, ****432****-****435**

function calls, 459

variables, for loops, 56

**decrement operators, ****267****-****270****, ****448****-****449**

**defined names, constants, #define statement, ****297****-****311**

**defining**

arrays, 96-106

functions, 119-122, 458

header files, 471-473

pointer variables, 234-237

**derived data types, ****435****-****440**

multidimensional arrays, 436-437

pointers, 440

single-dimensional arrays, 435

structures, 437-439

unions, 439-440

variable-length arrays, 436

**diagraphs, ****427**

**directives, preprocessor, ****465****-****470**

#error, 467

#if, 467-468

#ifdef, 468

#ifndef, 468

#include, 468-469

#line, 469

#pragma, 469

#undef, 469-470

**displayConvertedNumber() function, ****152**

**displaying**

character strings, 199-202

variable values, 15-17

**do statement, ****60****-****63****, ****461**

**double acos (x) function, ****486**

**double acosh (x) function, ****487**

**double asin (x) function, ****487**

**double asinh (x) function, ****487**

**double atan (x) function, ****487**

**double atan2 (y, x) function, ****487**

**double atanh (x) function, ****487**

**double atof (s) function, ****483**

**double carg (z) function, ****491**

**double ceil (x) function, ****487**

**double cimag (z) function, ****492**

**double complex cabs (z) function, ****491**

**double complex cacos (z) function, ****491**

**double complex cacosh (z) function, ****491**

**double complex casin (z) function, ****491**

**double complex casinh (z) function, ****491**

**double complex catan (z) function, ****491**

**double complex catanh (z) function, ****492**

**double complex ccos (z) function, ****492**

**double complex ccosh (z) function, ****492**

**double complex cexp (z) function, ****492**

**double complex clog (z) function, ****492**

**double complex conj (z) function, ****492**

**double complex cpow (y, z) function, ****492**

**double complex cproj (z) function, ****492**

**double complex creal (z) function, ****492**

**double complex csin (z) function, ****492**

**double complex csinh (z) function, ****492**

**double complex csqrt (z) function, ****492**

**double complex ctan (z) function, ****492**

**double complex ctanh (z) function, ****492**

**double copysign (x, y) function, ****487**

**double cos (r) function, ****487**

**double cosh (x) function, ****487**

**double data type, ****21****-****24****, ****28****, ****433**

**double erf (x) function, ****487**

**double erfc (x) function, ****487**

**double exp (x) function, ****487**

**double expm1 (x) function, ****487**

**double fabs (x) function, ****488**

**double fdim (x, y) function, ****488**

**double floor (x) function, ****488**

**double fma (x, y, z) function, ****488**

**double fmax (x, y) function, ****488**

**double fmin (x, y) function, ****488**

**double fmod (x, y) function, ****488**

**double frexp (x, exp) function, ****488**

**double ldexp (x, n) function, ****488**

**double lgamma (x) function, ****488**

**double log (x) function, ****488**

**double log1p (x) function, ****489**

**double log2 (x) function, ****489**

**double log10 (x) function, ****489**

**double logb (x) function, ****489**

**double modf (x, ipart) function, ****489**

**double nan (s) function, ****490**

**double nearbyint (x) function, ****490**

**double nextafter (x, y) function, ****490**

**double nexttoward (x, ly) function, ****490**

**double pow (x, y) function, ****490**

**double remainder (x, y) function, ****490**

**double remquo (x, y, quo) function, ****490**

**double rint (x) function, ****490**

**double round (x) function, ****490**

**double scalbln (x, n) function, ****490**

**double scalbn (x, n) function, ****490**

**double sin (r) function, ****490**

**double sinh (x) function, ****490**

**double sqrt (x) function, ****490**

**double strtod (s, end) function, ****483****-****484**

**double tan (r) function, ****490**

**double tanh (x) function, ****490**

**double tgamma (x) function, ****490**

**double trunc (x) function, ****490**

**double_Complex data type, ****433**

**dynamic memory allocation, ****384****-****389**

free() function, 387-389

**dynamic memory allocation functions, ****484****-****485**

**E**

**else-if statement, ****76****-****83**

**enumerated data types, ****319****, ****441**

extending data types, 319-323

**enumeration constants, ****432**

**equality, character strings, testing for, ****202****-****204**

**equalStrings() function, ****202****-****204****, ****219**

**errors, code, ****8****-****9**

**escape characters, character strings, ****215****-****217**

**exchange() function, ****254****-****255**

**Exclusive-OR operator, ****282****-****283**

**executing, programs, ****9****-****10**

**exit() function, ****369****-****370**

**expressions, ****442**

arithmetic, 21, 30-39

arrays, basic operations, 451

compound literals, 454-455

constant, 445-446

data types, conversion of, 455-456

for loops, multiple, 55

operators, 443-445

arithmetic, 446-447

assignment, 449

bitwise, 448

comma, 451

conditional, 449-450

decrement, 448-449

increment, 448-449

logical, 447

relational, 447-448

sizeof, 450-451

type cast, 450

pointers, 237-238

basic operations, 452-454

structures

basic operations, 452

using in, 166-169

**extendibility, programs, #define statement, ****301****-****302**

**extending data types, ****319**

data type conversions, 325-328

enumerated data types, 319-323

**external variables, ****334****-****337****, ****456**

versus static, 337-339

**F**

**factorial() function, ****158****-****159**

**factorials, calculating recursively, ****158****-****159**

**fclose() function, ****365****-****367**

**fgets() function, ****367****-****368**

**Fibonacci numbers, generating, ****103****-****104**

**fields**

bits, 291-295

for loops, omitting, 55

**FILE *fopen (fileName, accessMode) function, ****478**

**FILE *freopen (fileName, accessMode, filePtr) function, ****479**

**FILE *tmpfile (void) function, ****482**

**FILE pointers, I/O (input/output), ****368****-****369**

**files**

closing, fclose() function, 365-367

copying, 365-366

header, 471-473

using effectively, 339-340

Makefile, 341-342

naming, 7

opening, 362-364

programs, dividing into multiple, 331-334

reading and writing entire lines of data from and to, 367-368

reading single character from, 364

redirecting I/O (input/output) to, 358-362

removing, 370-371

renaming, 370

specifying lists and dependencies, 341-342

system include, 313-314

**findEntry() function, ****257**

**flags, printf(), ****347**

**float data type, ****21****-****23****, ****28****, ****433**

**float strtof (s, end) function, ****484**

**float_Complex data type, ****433**

**floating-point constants, ****430**

**floating-point conversions, ****36****-****38**

**fopen() function, ****362****-****364**

**for loops**

nested, 53-55

variants, 55-56

**for statement, ****44****-****51****, ****461**

**formatted I/O (input/output), ****346****-****358**

printf() function, 346-353

**formatting data**

printf() function, 346-353

scanf() function, 353-358

**FORTRAN (FORmula TRANslation) language, ****6**

**fprintf() function, ****367****, ****392****, ****482**

**fputs() function, ****367****-****368**

**free() function, ****387****-****389**

**fscanf() function, ****367****, ****482**

**functions, ****119**

absoluteValue(), 128-134

addEntry(), 388

alphabetic(), 210

arguments, 123-124

checking, 133-137

declaring type, 133-135

arrays, 137-151

changing elements in, 141-143

multidirectional, 146-151

arraySum(), 262-264

atoi(), 393

automatic local variables, 124-126

calculateTriangularNumber(), 124-125

calling, 121-122, 130-137, 459

gdb (GNU Debugger), 407-408

character, 476-477

concat(), 197-201

convertNumber(), 152-154

copyString(), 264-266, 269-270

countWords(), 210-211

defining, 119-122, 458

displayConvertedNumber(), 152

dynamic memory allocation, 484-485

equalStrings(), 202-204, 219

exchange(), 254-255

exit(), 369-370

external versus static, 337-339

factorial(), 158-160

fclose(), 365-367

fgets(), 367-368

findEntry(), 257

fopen(), 362-364

fprintf(), 367, 392, 482

fputs(), 367-368

free(), 387-389

fscanf(), 367, 482

gcd(), 125-128

general utility, 492-494

getc(), 364

getchar(), 207-208, 346, 362

getNumberAndBase(), 151

global variables, 151-155

I/O (input/output), 477-482

isLeapYear(), 172

lookup(), 221-226

main(), 13, 119-120, 126

math, 485-492

memory, 475-476

in-memory format conversion, 482-483

minimum(), 138-141

numberOfDays(), 169-172

perror(), 371

pointers, 252-258, 272-273, 460

print_list(), 252

printf(), 13-17, 31-32, 119, 123, 137, 269, 345, 358

formatting data, 346-353

printMessage(), 120-121

process(), 393-394

prototype declaration, 124

putc(), 364

putchar(), 346

readLine(), 208-210

recursive, 158-160

remove(), 370-371

return types, declaring, 133-135

returning results, 126-130

rotate(), 288-291, 314-315

scanf(), 59, 119, 177, 204-206, 358, 392

formatting data, 353-358

shift, 286-288

sort(), 143

sprintf(), 482-483

squareRoot(), 131-134, 137, 155-156

sscanf(), 482-483

static versus external, 337-339

storage classes, 456

string, 474-475

stringLength(), 198, 217

string-to-number, 483-484

structures, 169-177

test(), 254

top-down programming, 137

variables

automatic, 155-158

static, 155-158

writing, 120

**G**

**gcc command, ****7****, ****495****, ****506**

command-line options, 496-497

compiling programs, 495-497

general format, 495

**gcd() function, ****125****-****128**

**gdb (GNU Debugger)**

calling functions, 407-408

commands, 410-411

help, 408-409

controlling program execution, 402-406

debugging programs, 397-411

working with variables, 400-401

listing and deleting breakpoints, 406

obtaining stack trace, 406-407

setting arrays and structures, 407-408

source file display, 401

**general utility functions, ****492****-****494**

**generating**

Fibonacci numbers, arrays, 103-104

prime numbers, arrays, 104-106

**getc() function, ****364**

**getchar() function, ****207****-****208****, ****346****, ****362**

**getNumberAndBase() function, ****151**

**global variables, functions, ****151****-****155**

**goto statement, ****373****-****374****, ****461**

**grep command (Unix), ****343****-****344**

**H**

**Harbison, Samuel P. III, ****505**

**header files, ****471****-****473**

using effectively, 339-340

**help command (GDB), ****408****-****409**

**I**

**identifiers, ****428**

predefined, 470

**IDEs (Integrated Development Environments), ****10****, ****506****-****507**

**if ( freopen ("inputData," "r", stdin) == NULL ) function, ****479**

**if statements, ****65****-****83****, ****461****-****462**

compound relational tests, 72-74

else-if, 76-83

if-else, 69-72

nested, 74-76

**if-else statement, ****69****-****72**

**illustrating**

arrays and structures, 186-187

pointers, 235

structures, 165

**_Imaginary data type, ****40**

**increment operators, ****267****-****270****, ****448****-****449**

**indirection, pointers, ****233****-****234**

**initializing**

arrays, 106-108

character strings, 199-202

structures, 178-179

**in-memory format conversion functions, ****482****-****483**

**input, program, ****51****-****56**

**inputting character strings, ****204****-****206**

**instances, OOP (object-oriented programming), ****414****-****416**

**instruction set, computers, ****5**

**int abs (n) function, ****493**

**int atoi (s) function, ****483**

**int atol (s) function, ****483**

**int atoll (s) function, ****483**

**int data type, ****28****, ****433**

**int fclose (filePtr) function, ****478**

**int ferror (filePtr) function, ****478**

**int fflush (filePtr) function, ****478**

**int fgetc (filePtr) function, ****478**

**int fgetpos (filePtr, fpos) function, ****478**

**int fpclassify (x) function, ****485**

**int fprintf (filePtr, format, arg1, arg2, argn) function, ****479**

**int fputc (c, filePtr) function, ****479**

**int fputs (buffer, filePtr) function, ****479**

**int fscanf (filePtr, format, arg1, arg2, argn) function, ****480**

**int fseek (filePtr, offset, mode) function, ****480**

**int fsetpos (filePtr, fpos) function, ****480**

**int getc (filePtr) function, ****480**

**int getchar (void) function, ****480**

**int hypot (x, y) function, ****488**

**int ilogb (x) function, ****488**

**int isfin (x) function, ****486**

**int isgreater (x, y) function, ****486**

**int isgreaterequal (x, y) function, ****486**

**int isinf (x) function, ****486**

**int islessequal (x, y) function, ****486**

**int islessgreater (x, y) function, ****486**

**int isnan (x) function, ****486**

**int isnormal (x) function, ****486**

**int isunordered (x, y) function, ****486**

**int printf (format, arg1, arg2, argn) function, ****481**

**int putc (c, filePtr) function, ****481**

**int putchar(c) function, ****481**

**int puts (buffer) function, ****481**

**int remove (fileName) function, ****481**

**int rename (fileName1, fileName2) function, ****481**

**int scanf (format, arg1, arg2, argn) function, ****482**

**int signbit (x) function, ****486**

**int strcmp (s1, s2) function, ****474**

**int strncmp (s1, s2, n) function, ****475**

**int system (s) function, ****494**

**int tolower(c) function, ****477**

**int toupper(c) function, ****477**

**int ungetc (c, filePtr) function, ****482**

**integer arithmetic, ****33****-****39**

**integer constants, ****22****, ****429****-****430**

**integer-point conversions, ****36****-****38**

**integers**

absolute values, calculating, 128-130

if statements, 66

base conversions, 109-111

**Integrated Development Environments (IDEs), ****10****, ****506****-****507**

**interpreters, ****10**

**_Introduction to Object-Oriented Programming, The_****, ****507**

**I/O (input/output), ****345**

character, 346

exit() function, 369-370

fclose() function, 365-367

fgets() function, 367-368

FILE pointers, 368-369

fopen() function, 362-364

formatted, 346-358

printf() function, 346-353

fprintf() function, 367

fputs() function, 367-368

fscanf() function, 367

getc() function, 364

putc() function, 364

redirecting to files, 358-362

remove() function, 370-371

rename() function, 370

**I/O (input/output) functions, ****477****-****482**

**isLeapYear() function, ****172**

**J-K**

**JavaScript,**

**Kernighan, Brian W., ****505**

**keywords**

const, 442

pointers, 251-252

restrict, 442

**Kochan, Stephen, ****508**

**L**

**languages, programming, ****5****-****6**

interpreters, 10

**left shift operator, ****285****-****288**

**Liberty, Jesse, ****507**

**linked lists, pointers, ****243****-****251**

**Linux, ****7**

**literals, compound, ****454****-****455**

initializing structures, 178-179

**logical operators, ****447**

**long double data type, ****433**

**long double strtold (s, end) function, ****484**

**long double_Complex data type, ****433**

**long ftell (filePtr) function, ****480**

**long int data type, ****26****-****28****, ****433**

**long int labs (l) function, ****493**

**long int lrint (x) function, ****489**

**long int lround (x) function, ****489**

**long int strtol (s, end, base) function, ****484**

**long long int data type, ****27****-****28**

**long long int llabs (ll) function, ****493**

**long long int llrint (x) function, ****489**

**long long int llround (x) function, ****489**

**long long int strtoll (s, end, base) function, ****484**

**lookup() function, ****221****-****226**

**loops, for**

nested, 53-55

variants, 55-56

**M**

**Mac OS X, ****7**

**macros, DEBUG, ****395****-****396**

**main() routine, ****119****-****120****, ****126****, ****137**

**make utility, ****341****-****342**

**Makefile, ****341****-****342**

**math functions, ****485****-****492**

**memory addresses, pointers, ****273****-****275**

**memory allocation, dynamic, ****384****-****389**

**memory functions, ****475****-****476**

**methods, OOP (object-oriented programming), ****414****-****416**

**Microsoft Windows, ****7**

**MinGW (Minimalist GNU for Windows), ****506**

**minimum() function, ****138****-****141**

**mistakes, programming, ****499****-****503**

**modifiers, type, ****442**

**modular operator, ****35****-****36**

**modules, communication between, ****334****-****340**

**multibyte characters, character strings, ****432**

**multidimensional arrays, ****113****-****115****, ****436****-****437**

**multidirectional arrays, ****146****-****151**

**multiple expressions, for loops, ****55**

**N**

**naming files, ****7**

**nested if statements, ****74****-****76**

**nested loops, for, ****53****-****55**

**Newton-Raphson Iteration Technique, ****131****-****133**

**null statement, ****374****-****375****, ****462**

**null string, ****211****-****214**

**numberOfDays() function, ****169****-****172**

**numbers**

Fibonacci, generating, 103-104

prime, generating, 104-106

**numread = fread (text, sizeof (char), 80, in_file) function, ****479**

**O**

**objects, OOP (object-oriented programming), ****413****-****414**

**omitted variable, ****456**

**omitting fields, for loops, ****55**

**ones complement operator, ****283****-****285**

**OOP (object-oriented programming)**

defining

C# class to work with fractions, 424-426

C++ class, 421-424

objective-C class, 417-421

instances, 414-416

methods, 414-416

objects, 413-414

writing program to work with fractions, 416

**OpenGroup.org, ****506**

**opening files, fopen() function, ****362****-****364**

**operating systems, ****6****-****7**

**operations, pointers, ****271****-****272**

**operators, ****443****-****445**

##, 310

arithmetic, 31, 446-447

assignment, 39, 141-143, 449

bit, 278-291

Exclusive-OR, 282-283

left shift, 285-288

ones complement, 283-285

right shift, 286-288

bitwise, 448

AND, 279-281

Inclusive-OR, 281-282

comma, 378, 451

conditional, 90-92, 449-450

decrement, 267-270, 448-449

increment, 267-270, 448-449

logical, 447

modular, 35-36

relational, 46-50, 447-448

sizeof, 450-451

type cast, 38-39, 450

unary minus, 33-39

**optimization, programs, ****262**

**output, aligning, ****50****-****51**

**P**

**perror() function, ****371**

**Petzold, Charles, ****507**

**Plauger, P. J., ****505**

**pointers, ****233****, ****440**

arrays, 258-270, 453-454

basic operations, 452-454

character strings, 264-266

constant, 266-267

expressions, 237-238

functions, 252-258, 272-273, 460

illustrating, 235

indirection, 233-234

keyword const, 251-252

linked lists, 243-251

memory addresses, 273-275

operations, 271-272

structures, 239-251, 453-454

variables, defining, 234-237

**portability, programs, #define statement, ****302****-****303**

**Prata, Stephen, ****507**

**precision modifiers, printf() function, ****347**

**predefined identifiers, ****470**

**preprocessor, ****297****, ****464**

conditional compilation, 314-317

debugging programs, 391-397

directives, 465-470

#define, 465-467

#error, 467

#if, 467-468

#ifdef, 468

#ifndef, 468

#include, 468-469

#line, 469

#pragma, 469

#undef, 469-470

statements

#define statement, 297-311

#elif statement, 316-317

#else statement, 315

#endif, 316

#if statement, 316-317

#ifdef, 314-316

#include statement, 311-314

#undef statement, 317-

trigraph sequences, 464

**prime numbers, generating, arrays, ****104****-****106**

**print_list() function, ****252**

**printf() function, ****13****-****17****, ****31****-****32****, ****119****, ****123****, ****137****, ****269****, ****345****, ****358**

conversion characters, 348

flags, 347

formatting data, 346-353

illustrating formats, 349-351

precision and width modifiers, 347

type modifiers, 347

**printMessage() function, ****120****-****121**

**process() function, ****393****-****394**

**program looping, ****43**

do statement, 60-63

program input, 51-56

for statement, 44-51

triangular numbers, 43-44

while statement, 56-60

**programming**

common mistakes, 499-503

OOP (object-oriented programming), 413

defining C# class to work with fractions, 424-426

defining C++ class, 421-424

defining objective-C class, 417-421

instances, 414-416

methods, 414-416

writing program to work with fractions, 416

top-down, 137

**_Programming C# 3.0_****, ****507**

**_Programming in Objective-C_****, ****508**

**_Programming in the Key of C#_****, ****507**

**programming languages, ****5****-****6**

interpreters, 10

OOP (object-oriented programming), objects, 413-414

**programs, ****5**

building, 9

comments, 17-19, 429

compiling, 7-12

conditional compilation, 314-317

gcc command, 495-497

debugging, 391

gdb (GNU Debugger), 397-411

preprocessor, 391-397

dividing into multiple files, 331-334

executing, 9-10

extendibility, #define statement, 301-302

first, assessing, 13-15

forcing termination, exit() function, 369-370

optimization, 262

portability, #define statement, 302-303

running, 11, 12-13

**prototype declaration, functions, ****124**

**putc() function, ****364**

**putchar() function, ****346**

**Q-R**

**qualifiers, type, ****379**

**ranges, integers, ****23**

**reading character strings, ****205**

**readLine() function, ****208****-****210**

**recursive functions, ****158****-****160**

**register qualifier, ****379**

**register variable, ****456**

**relational operators, ****46****-****50****, ****447****-****448**

**remove() function, ****370****-****371**

**rename() function, ****370****-****371**

**renaming files, rename() function, ****370****-****371**

**restrict keyword, ****442**

**restrict qualifier, ****379****-****380**

**results, functions, returning, ****126****-****130**

**return statement, ****462****-****463**

**return types, functions, declaring, ****133****-****135**

**returning function results, ****126****-****130**

**right shift operator, ****286****-****288**

**Ritchie, Dennis M., ****505**

**rotate() function, ****288****-****291****, ****314****-****315**

**rotating bits, ****288****-****291**

**running programs, ****11****-****13**

**S**

**scanf() function, ****59****, ****119****, ****177****, ****204****-****206****, ****358****, ****392**

conversion characters, 353

conversion modifiers, 353

formatting data, 353-358

**sed command (Unix), ****343****-****344**

**shift functions, ****286****-****288**

**short int data type, ****27****-****28****, ****433**

**single-character input, character strings, ****206****-****211**

**single-dimensional arrays, ****435**

**size_t fread (buffer, size, n, filePtr) function, ****479**

**size_t fwrite (buffer, size, n, filePtr) function, ****480**

**size_t strcspn (s1, s2) function, ****474**

**size_t strlen (s) function, ****474**

**size_t strspn (s1, s2) function, ****475**

**size_t strxfrm (s1, s2, n) function, ****475**

**sizeof operator, ****450****-****451**

**sort() function, ****143**

**sorting arrays, ****143**

**source file display, gdb (GNU Debugger), ****401**

**source files, compiling multiple from command line, ****332****-****334**

**specifiers, data types, ****26****-****28**

**sprintf() function, ****482****-****483**

**square roots, calculating, ****130****-****133**

**squareRoot() function, ****131****-****134****, ****137****, ****155****-****156**

**sscanf() function, ****482****-****483**

**stack traces, obtaining, gdb (GNU Debugger), ****406****-****407**

**_Standard C Library, The_****, ****505**

**standard header files, ****471****-****473**

**statements, ****460**

break, 62, 460

compound, 460

continue, 62-63, 460

debug, adding with preprocessor, 391-392

#define, preprocessor, 297-311

do, 60-63, 461

for, 44-51, 461

goto, 373-374, 461

if, 65-83, 461-462

compound relational tests, 72-74

else-if, 76-83

if-else, 69-72

nested, 74-76

#include, preprocessor, 311-314

null, 374-375, 462

preprocessor

#elif, 316-317

#else, 315

#endif, 316

#if, 316-317

#ifdef, 314-316

#ifndef, 314-316

#undef, 317

return, 462-463

switch, 83-86, 463-464

typedef, 441

extending data types, 323-325

while, 56-60, 464

**static variables, ****456**

versus external, 337-339

**stderr FILE pointer, ****368****-****369**

**stdin FILE pointer, ****368****-****369**

**stdout FILE pointer, ****368****-****369**

**Steele, Guy L. Jr., ****505**

**storage classes, ****456**

functions, 456

variables, 456

**storage sizes, integers, ****23**

**storing dates, structures, ****164****-****169**

**string functions, ****474****-****475**

**stringLength() function, ****198****, ****217**

**strings, character, ****193****-****194**

arrays, 218-226

arrays of characters, 194-196

character operations, 226-229

concatenating, 200-201

constant strings, 217-218

counting characters in, 198-199

displaying, 199-202

escape characters, 215-217

initializing, 199-202

inputting, 204-206

null string, 211-214

pointers, 264-267

reading, 205

single-character input, 206-211

structures, 218-226

testing for equality, 202-204

variable-length, 197-214

**string-to-number routines, ****483****-****484**

**Stroustrup, Bjarne, ****421****, ****507**

**structures, ****163****-****164****, ****437****-****439**

arrays, 180-181, 185-186

basic operations, 452

character strings, 218-226

containing structures, 183-185

functions, 169-177

illustrating, 165, 186-187

initializing, 178-179

pointers, 239-251

setting, gdb (GNU Debugger), 407-408

storing dates, 164-169

storing time, 175-177

using in expressions, 166-169

variants, 189

**switch statement, ****83****-****86****, ****463****-****464**

**system ("mkdir /usr/tmp/data") function, ****494**

**system include files, ****313****-****314**

**T**

**tables, prime numbers, generating, ****86****-****87**

**test() function, ****254**

**testing character strings for equality, ****202****-****204**

**tests, compound relational, if statements, ****72****-****74**

**text editors, ****7**

**top-down programming, ****137**

**triangular numbers, ****43****-****44**

**trigraph sequences, preprocessor, ****464**

**type cast operator, ****38****-****39****, ****450**

**type definitions, ****319**

**type modifiers, ****442**

printf() function, 347

**type qualifiers, ****379****-****380**

**typedef statement, ****441**

extending data types, 323-325

**U**

**unary minus operators, ****33****-****39**

**unions, ****375****-****378****, ****439****-****440**

**universal character names, ****428**

**Unix, ****7**

**Unix utilities, ****343****-****344**

**unsigned char data type, ****433**

**unsigned int constant, ****27****-****28**

**unsigned int data type, ****433**

**unsigned long int strtoul (s, end, base) function, ****484**

**unsigned long long int strtoull (s, end, base) function, ****484**

**unsigned specifier, ****278**

**utilities**

cvs, 343

make, 341-342

Unix, 343-344

**V**

**values, variables, displaying, ****15****-****17**

**variable-length arrays, ****115****-****117****, ****436**

**variable-length character strings, ****197****-****214**

**variables, ****21****, ****29****-****30**

auto, 456

automatic local, 124-126, 155-158

_Bool, 24-26

Boolean, 86-90

char, 24

declaring, for loops, 56

displaying values of, 15-17

extern, 456

external, 334-337

versus static, 337-339

global, functions, 151-155

omitted, 456

pointers, defining, 234-237

register, 456

static, 155-158, 456

versus external, 337-339

storage classes, 456

volatile, 442

working with, gdb (GNU Debugger), 400-401

**variants**

for loops, 55-56

structures, 189

**vim text editor, ****7**

**Visual Studio, ****506**

**void *calloc (n, size) function, ****484**

**void *malloc (size) function, ****485**

**void *memchr (m1, c, n) function, ****476**

**void *memcmp (m1, m2, n) function, ****476**

**void *memcpy (m1, m2, n) function, ****476**

**void *memmove (m1, m2, n) function, ****476**

**void *memset (m1, c, n) function, ****476**

**void *realloc (pointer, size) function, ****485**

**void clearerr (filePtr) function, ****477**

**void data type, ****433**

**void exit (n) function, ****493**

**void free (pointer) function, ****485**

**void perror (message) function, ****481**

**void qsort (arr, n, size, comp_fn) function, ****493****-****494**

**void rewind (filePtr) function, ****481**

**void srand (seed) function, ****494**

**volatile qualifier, ****379**

**volatile variable, ****442**

**W-Z**

**while statement, ****56****-****60****, ****464**

**wide character constants, ****431**

**wide character string constants, ****432**

**width modifiers, printf() function, ****347**

**writing functions, ****120**
