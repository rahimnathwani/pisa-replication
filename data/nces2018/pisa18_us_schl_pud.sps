*------------------------------------------------------------------------------*
 |                                                                             |
 |              2018 Program for International Student Assessment              |
 |                           Public-Use School Data                            |
 |                                                                             |
 |                                                                             |
 |                      SPSS Data Definition Statements                        |
 |                                                                             |
 |                        Generated: 20NOV20:10:21:35                          |
 |                                                                             |
 | The FILE HANDLE statement specifies the name of the data file to read       |
 |                                                                             |
 | The DATA LIST statement specifies the name, type, decimal specification,    |
 | and location for each variable in the data file                             |
 |                                                                             |
 | The VARIABLE LABELS statement assigns variable labels                       |
 |                                                                             |
 | The MISSING VALUES statement assigns user-defined missing values            |
 |                                                                             |
 | The VALUE LABELS statement assigns value labels                             |
 |                                                                             |
 | The VARIABLE LEVEL statement assigns variable levels                        |
 |                                                                             |
 | The SAVE statement establishes where the output database is to be saved     |
 |                                                                             |
*------------------------------------------------------------------------------.

* Read the data file.

FILE HANDLE DATA / NAME="pisa18_us_schl_pud.dat" LRECL=16.
DATA LIST FILE=DATA /
   CNTRYID 1-3 CNT 4-6 (A) CNTSCHID 7-14 FRPL 15-16.

* Assign variable labels.

VARIABLE LABELS
   CNTRYID "Country Identifier"
   CNT "Country code 3-character"
   CNTSCHID "Intl. School ID"
   FRPL "NAT/Percentage of students eligible for free-/reduced-price lunch (Derived)".

* Assign user-defined missing values.

MISSING VALUES
  FRPL (95, 97 THRU 99).

* Assign Value Labels.

VALUE LABELS
    CNT
     "USA" "United States"
   /CNTRYID
     840 "United States"
   /FRPL
     1 "Less than 10 percent"
     2 "10 to 24.9 percent"
     3 "25 to 49.9 percent"
     4 "50 to 74.9 percent"
     5 "75 percent or more"
     95 "Valid skip"
     97 "Not applicable"
     98 "Invalid"
     99 "No response".
     
VARIABLE LEVEL
    CNTRYID CNT CNTSCHID (NOMINAL)
   /FRPL (ORDINAL).

SAVE OUTFILE='C:\p18pud\pisa18_us_schl_pud.sav'.

EXECUTE.
