*------------------------------------------------------------------------------*
 |                                                                             |
 |              2018 Program for International Student Assessment              |
 |                      Public-Use Teacher Interview Data                      |
 |                                                                             |
 |                                                                             |
 |                      SPSS Data Definition Statements                        |
 |                                                                             |
 |                        Generated: 20NOV20:10:27:44                          |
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

FILE HANDLE DATA / NAME="pisa18_us_tchr_pud.dat" LRECL=25.
DATA LIST FILE=DATA /
   CNTRYID 1-3 CNT 4-6 (A) CNTSCHID 7-14 CNTTCHID 15-22 TC186C01HA 23
   TC800C01HA 24-25.

* Assign variable labels.

VARIABLE LABELS
   CNTRYID "Country Identifier"
   CNT "Country code 3-character"
   CNTSCHID "Intl. School ID"
   CNTTCHID "Intl. Teacher ID"
   TC186C01HA "NAT/In what country were you born?"
   TC800C01HA "NAT/What is the highest level of formal education you have completed?".

* Assign user-defined missing values.

MISSING VALUES
  TC186C01HA (5, 7 THRU 9)
  TC800C01HA (95, 97 THRU 99).

* Assign Value Labels.

VALUE LABELS
    CNT
     "USA" "United States"
   /CNTRYID
     840 "United States"
   /TC186C01HA
     1 "The United States*"
     2 "Other country"
     5 "Valid skip"
     7 "Not applicable"
     8 "Invalid"
     9 "No response"
   /TC800C01HA
     1 "High school and/or some college courses"
     2 "Associate's degree"
     3 "Bachelor's degree"
     4 "Master's degree"
     5 "Doctoral or professional degree (e.g., PhD, M.D., J.D)"
     95 "Valid skip"
     97 "Not applicable"
     98 "Invalid"
     99 "No response".
 
VARIABLE LEVEL
   CNTRYID CNT CNTSCHID CNTTCHID TC186C01HA (NOMINAL)
   /TC800C01HA (ORDINAL).
   
SAVE OUTFILE='C:\p18pud\pisa18_us_tchr_pud.sav'.

EXECUTE.
