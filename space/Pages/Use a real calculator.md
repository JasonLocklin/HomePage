---
title: "Use a Real Calculator"
description: "Everyday arithmetic deserves a real calculator."
smallweb_ignore: true
tags:
- R
- cli
- computing
- soapbox
---
I've noticed a disturbing trend and it's painful to watch. The kind that makes your teeth hurt and eyeballs sweat. Well, maybe not quite, but here it is:
Ask a random person a simple arithmetic question, the type of thing where a bill has to be split or adding up the cost of a trip or checking a child’s homework - the type of math that comes up in day to day life. What happens next? Watch them pull up Google (or worse a chatbot interface), and type the calculation in the search bar. Yes, thats it, bear with me, I do have a point, and it is only marginally tangential to backseat-judging anyone’s choice of calculator.

For problems like this to be tied to an inefficient solution, technologists have failed somewhere, and failed consistantly for so long as to normalize backwards patterns like this. 

Besides the particular choice of calculator boiling a gallon of water's worth of energy on some server on the other side of the continent to send the answer to a handheld device so powerful it would have made an Apollo
engineer faint, this typically means carying out a calculation slower than could be done with calculator powered by a square centimeter of solar panel. We all have these pinnacle of digital technology devices in front of us, why are they used so backward? The math involved in rendering the interface and all the Internet routing to bring the answer entirely overshaddows the question at hand, and yet this becomes the go-to default.

This is about design. It should be both easier and faster to compute something on a powerful smartphone than a solar-powered calculator, and it shouldnt require any other computers to support it.

This connects with Cory Doctorows

## A little Alt-history: What if.

What's more interesting, let's *really* connect with that tech. Sure, you can use the calculator application with whatever desktop your computer, or some javascript behemoth on your phone. But consider the
humble CLI. Consider something that's been useful since the 70s. Early in that decade, interactive computing was all the rage. Myself, I can't imagine how exciting it was to go from painstakingly building
a stack of punch cards to drop off with the computer operator, to a screen that responds instantly to keypresses, but it must have been amazing. Around that time, some statistics professors decided they wanted
their non-computer-science students to be able to use terminals to do their work. They came up with the idea of an interactive command line that was both simple enough to let undergraduate students get going
within 5 minutes doing the calculations for their class, but powerful enough that their grad students could complete their PhD work without having to switch to god-awful Fortran (sorry, but not).
They came up with the `S` language, and it's been in use for this ever since. It was re-written for x86 back in the 90s and fortunately released as the open source `R` language, and today powers just about all
statistics development and a big chunk of the data science fad. Just like in the 70s, it's both powerful, and simple enough to install and use in 5 minutes for basic calculations. So why not connect
with your mainframe forebears and use it as your computer calculator?

Install the R base package, and run `R` from the command line. It starts fast, uses little RAM, saves all your history to a `.Rhistory` file in the same directory, and even saves your calculations for you
if you want to re-open it in the future and have your calculator's "memory" restored! If I need to do a quick calculation, I simply run `R`, then type the calculation (i.e., `> 350/7` or `> 2^8`). `R` will
obey order of operations, but use brackets liberally to avoid confusion, and feel free to save your answers to variables that get stored in the environment (i.e., `> vacation_cost = 1000+1300+(2500*2)`, and then
`> vacation_cost / 2` to split the bill). When you quit with `Ctrl+D` or `quit()`, it offers to save your environment to a file in the working directory called `.RData` that will be restored next time you run R
in that same directory. R is a weird language with deep roots into the experimental days of languages, inspired by Lisp and full of weirdos to today. If you decide to
really dive in and learn, I can say from experience, that it is a good tool to earn a living, but that's not necessary. It's also a cool, weird calculator with lots of history of computing tied up in it. It's also
fast, CLI, and lightweight. Enjoy.
