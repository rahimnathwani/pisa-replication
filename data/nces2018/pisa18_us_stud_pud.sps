*------------------------------------------------------------------------------*
 |                                                                             |
 |              2018 Program for International Student Assessment              |
 |                      Public-Use Student Interview Data                      |
 |                                                                             |
 |                                                                             |
 |                      SPSS Data Definition Statements                        |
 |                                                                             |
 |                        Generated: 20NOV20:10:24:47                          |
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

FILE HANDLE DATA / NAME="pisa18_us_stud_pud.dat" LRECL=47.
DATA LIST FILE=DATA /
   CNTRYID 1-3 CNT 4-6 (A) CNTSCHID 7-14 CNTSTUID 15-22 ST001C01TA 23-24
   RACETHC 25-26 ST005C01TA 27-28 ST007C01TA 29-30 ST011C17TA 31 ST011C18TA 32
   ST011C19TA 33 ST019AC01T 34 ST019BC01T 35 ST019CC01T 36 ST127A01TA 37
   ST127C01TA 38 ST127C02TA 39 ST127C03TA 40 ST022C01TA 41 ST225C01HA 42
   ST225C02HA 43 ST225C03HA 44 ST225C04HA 45 ST225C05HA 46 ST225C06HA 47.

* Assign variable labels.

VARIABLE LABELS
   CNTRYID "Country Identifier"
   CNT "Country code 3-character"
   CNTSCHID "Intl. School ID"
   CNTSTUID "Intl. Student ID"
   ST001C01TA "NAT/What grade are you in?"
   RACETHC "NAT/Collapsed derived student race/ethnicity"
   ST005C01TA "NAT/What is the highest level of schooling (not including college) completed by your mother?"
   ST007C01TA "NAT/What is the highest level of schooling (not including college) completed by your father?"
   ST011C17TA "NAT/Which of the following are in your home? A guest room"
   ST011C18TA "NAT/Which of the following are in your home? A high-speed Internet connection"
   ST011C19TA "NAT/Which of the following are in your home? A musical instrument"
   ST019AC01T "NAT/In what country were you and your parents born? You"
   ST019BC01T "NAT/In what country were you and your parents born? Mother"
   ST019CC01T "NAT/In what country were you and your parents born? Father"
   ST127A01TA "NAT/Have you ever repeated a grade? In kindergarten"
   ST127C01TA "NAT/Have you ever repeated a grade? In grades 1-6"
   ST127C02TA "NAT/Have you ever repeated a grade? In grades 7-9"
   ST127C03TA "NAT/Have you ever repeated a grade? In grades 10-12"
   ST022C01TA "NAT/What language do you speak at home most of the time?"
   ST225C01HA "NAT/Which of the following do you expect to complete? Less than high school"
   ST225C02HA "NAT/Which of the following do you expect to complete? High school (high school diploma or GED)"
   ST225C03HA "NAT/Which of the following do you expect to complete? Vocational/technical certificate (such as cosmetology or auto mechanics)"
   ST225C04HA "NAT/Which of the following do you expect to complete? Associate's degree (2-year degree from a community college)"
   ST225C05HA "NAT/Which of the following do you expect to complete? Bachelor's degree (4-year college degree)"
   ST225C06HA "NAT/Which of the following do you expect to complete? Master's degree/doctoral degree/professional degree (e.g., J.D. or M.D.)".

* Assign user-defined missing values.

MISSING VALUES
  RACETHC ST001C01TA ST005C01TA ST007C01TA (95, 97 THRU 99)
  ST011C17TA ST011C18TA ST011C19TA
  ST019AC01T ST019BC01T ST019CC01T ST022C01TA ST127A01TA 
  ST127C01TA ST127C02TA ST127C03TA (5, 7 THRU 9).

* Assign Value Labels.

VALUE LABELS
    CNT
     "USA" "United States"
   /CNTRYID
     840 "United States"
   /RACETHC
     1 "White, not Hispanic"
     2 "Black or African American"
     3 "Hispanic or Latino"
     4 "Asian"
     5 "Two or more races"
     6 "Other"
     95 "Valid skip"
     97 "Not applicable"
     98 "Invalid"
     99 "No response"
   /ST001C01TA
     1 "Grade 7"
     2 "Grade 8"
     3 "Grade 9"
     4 "Grade 10"
     5 "Grade 11"
     6 "Grade 12"
     95 "Valid skip"
     97 "Not applicable"
     98 "Invalid"
     99 "No response"
   /ST005C01TA
     1 "She completed grade 12 (high school diploma or GED)."
     2 "She completed grade 9."
     3 "She completed grade 6."
     4 "She did not complete grade 6."
     95 "Valid skip"
     97 "Not applicable"
     98 "Invalid"
     99 "No response"
   /ST007C01TA
     1 "He completed grade 12 (high school diploma or GED)."
     2 "He completed grade 9."
     3 "He completed grade 6."
     4 "He did not complete grade 6."
     95 "Valid skip"
     97 "Not applicable"
     98 "Invalid"
     99 "No response"
   /ST011C17TA ST011C18TA ST011C19TA
     1 "Yes"
     2 "No"
     5 "Valid skip"
     7 "Not applicable"
     8 "Invalid"
     9 "No response"
   /ST019AC01T ST019BC01T ST019CC01T
     1 "United States*"
     2 "Other country"
     5 "Valid skip"
     7 "Not applicable"
     8 "Invalid"
     9 "No response"
   /ST022C01TA
     1 "English"
     2 "Spanish"
     3 "Other language"
     5 "Valid skip"
     7 "Not applicable"
     8 "Invalid"
     9 "No response"
   /ST127A01TA ST127C01TA ST127C02TA ST127C03TA
     1 "No, never"
     2 "Yes, once"
     3 "Yes, twice or more"
     5 "Valid skip"
     7 "Not applicable"
     8 "Invalid"
     9 "No response"
   /ST225C01HA ST225C02HA ST225C03HA ST225C04HA ST225C05HA ST225C06HA
     0 "Not checked"
     1 "Checked".
     
VARIABLE LEVEL
    CNTRYID CNT CNTSCHID CNTSTUID ST011C17TA ST011C18TA ST011C19TA 
    ST019AC01T ST019BC01T ST019CC01T ST022C01TA ST127A01TA 
    ST127C01TA ST127C02TA ST127C03TA ST225C01HA ST225C02HA 
    ST225C03HA ST225C04HA ST225C05HA ST225C06HA RACETHC (NOMINAL) 
   /ST001C01TA ST005C01TA ST007C01TA (ORDINAL).
   
SAVE OUTFILE='C:\p18pud\pisa18_us_stud_pud.sav'.

EXECUTE.
