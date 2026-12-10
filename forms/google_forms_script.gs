/**
 * Creates the "Web Application Evaluation" Google Form (Data Collection final project).
 *
 * How to use:
 *   1. Go to https://script.google.com and click "New project".
 *   2. Delete the default code, paste this whole file and save.
 *   3. Select the function "createEvaluationForm" and click "Run" (accept the permissions).
 *   4. Open "Execution log": it shows the link to answer the form and the link to edit it.
 *
 * Google Forms has no "show this question if..." option: the conditional logic is done with
 * sections and "go to section based on answer". Google Forms has no calculated field either:
 * the satisfaction level is computed in the responses spreadsheet (column "Satisfaction level").
 */
function createEvaluationForm() {
  var LIKERT = ['Strongly disagree', 'Disagree', 'Neutral', 'Agree', 'Strongly agree'];

  var form = FormApp.create('Web Application Evaluation');
  form.setDescription(
    'This form collects users’ feedback on the web application developed as part of the Data Collection ' +
    'exam project. Its purpose is to assess the quality of the interface, the usefulness and reliability of its ' +
    'features (data scraping, download of raw data, data dashboard and access to the forms), any issues ' +
    'encountered, and overall user satisfaction, in order to identify ways to improve the application. ' +
    'Filling in the form takes about 5 to 10 minutes.');
  form.setProgressBar(true);
  form.setConfirmationMessage(
    'Thank you for your valuable feedback! Your comments will help us improve the application.');

  // ---------------- SECTION 1: Evaluator information
  form.addSectionHeaderItem().setTitle('Section 1: Evaluator information');
  form.addDateItem().setTitle('Evaluation date').setRequired(true);
  form.addTextItem().setTitle('Your name (optional)').setRequired(false);
  var role = form.addMultipleChoiceItem().setTitle('Your role / profession').setRequired(true);

  // shown only if role = Other
  var pageOther = form.addPageBreakItem().setTitle('Section 1: Evaluator information (other profession)');
  form.addTextItem().setTitle('Other profession').setRequired(true);

  var pageAccess = form.addPageBreakItem().setTitle('Section 1: Evaluator information (use of the application)');
  form.addMultipleChoiceItem().setTitle('How did you access the application?')
      .setChoiceValues(['Computer', 'Tablet', 'Smartphone']).setRequired(true);
  var firstTime = form.addMultipleChoiceItem().setTitle('Is this your first time using the application?')
      .setRequired(true);

  // shown only if first time = No
  var pageTimes = form.addPageBreakItem().setTitle('Section 1: Evaluator information (previous use)');
  form.addMultipleChoiceItem().setTitle('How many times have you used it before?')
      .setChoiceValues(['2 to 3 times', '4 to 5 times', 'More than 5 times']);

  // ---------------- SECTION 2: First impression and interface
  var page2 = form.addPageBreakItem().setTitle('Section 2: First impression and interface');
  [
    'The interface is attractive and well designed',
    'The application is easy to navigate',
    'Menus and buttons are clearly labeled',
    'The application loads quickly',
    'The application works well on my device'
  ].forEach(function (title) {
    form.addMultipleChoiceItem().setTitle(title).setChoiceValues(LIKERT).setRequired(true);
  });

  // ---------------- SECTION 3: Features and performance
  form.addPageBreakItem().setTitle('Section 3: Features and performance');
  form.addCheckboxItem().setTitle('Which features did you test?')
      .setChoiceValues(['Data collection (scraping)', 'Download', 'Filling in the form', 'Data dashboard'])
      .setRequired(true);
  [
    'The features meet my needs',
    'The features are easy to use',
    'The results provided are accurate',
    'The application helps me complete my tasks efficiently',
    'The instructions and help are clear and useful'
  ].forEach(function (title) {
    form.addMultipleChoiceItem().setTitle(title).setChoiceValues(LIKERT).setRequired(true);
  });

  // ---------------- SECTION 4: Issues encountered
  form.addPageBreakItem().setTitle('Section 4: Issues encountered');
  var problems = form.addMultipleChoiceItem().setTitle('Did you encounter any problems or errors?')
      .setRequired(true);

  // shown only if problems = Yes
  var pageProblems = form.addPageBreakItem().setTitle('Section 4: Issues encountered (details)');
  form.addCheckboxItem().setTitle('What type(s) of problem(s)?')
      .setChoiceValues(['Loading error', 'Display issue', 'Non-working feature', 'Data loss',
                        'Slow performance', 'Confusing interface', 'Other']);
  form.addParagraphTextItem().setTitle('Please describe the problem(s) in detail');

  // ---------------- SECTION 5: Overall satisfaction
  var page5 = form.addPageBreakItem().setTitle('Section 5: Overall satisfaction');
  form.addScaleItem().setTitle('Overall rating of the application')
      .setHelpText('Integer from 0 to 10. Satisfaction level: 9-10 Excellent, 7-8 Very good, 5-6 Good, 3-4 Fair, 0-2 Poor.')
      .setBounds(0, 10).setLabels('0', '10').setRequired(true);
  form.addMultipleChoiceItem().setTitle('Would you recommend this application?')
      .setChoiceValues(['Yes, definitely', 'Yes, probably', 'Maybe', 'Probably not', 'No']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Would you use this application again?')
      .setChoiceValues(['Yes, regularly', 'Yes, occasionally', 'Maybe', 'Probably not', 'No']).setRequired(true);

  // ---------------- SECTION 6: Suggestions for improvement
  form.addPageBreakItem().setTitle('Section 6: Suggestions for improvement');
  form.addParagraphTextItem().setTitle('What are the main strengths of this application?').setRequired(true);
  form.addParagraphTextItem().setTitle('What could be improved?').setRequired(true);
  form.addParagraphTextItem().setTitle('What missing features would you like to see added?').setRequired(false);
  form.addParagraphTextItem().setTitle('Additional comments or suggestions').setRequired(false);

  // ---------------- Conditional logic (go to section based on answer)
  var roles = ['Student', 'Teacher', 'Researcher', 'Data analyst', 'Developer', 'Project manager'];
  var roleChoices = roles.map(function (r) { return role.createChoice(r, pageAccess); });
  roleChoices.push(role.createChoice('Other', pageOther));
  role.setChoices(roleChoices);

  firstTime.setChoices([
    firstTime.createChoice('Yes', page2),
    firstTime.createChoice('No', pageTimes)
  ]);

  problems.setChoices([
    problems.createChoice('Yes', pageProblems),
    problems.createChoice('No', page5)
  ]);

  // ---------------- Responses spreadsheet with the satisfaction level
  var ss = SpreadsheetApp.create('Web Application Evaluation (Responses)');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
  SpreadsheetApp.flush();
  Utilities.sleep(3000);

  ss = SpreadsheetApp.openById(ss.getId());
  var sheet = ss.getSheets().filter(function (s) { return s.getName().indexOf('Form') === 0; })[0] || ss.getSheets()[0];
  var headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
  var ratingCol = headers.indexOf('Overall rating of the application') + 1;
  if (ratingCol > 0) {
    var letter = sheet.getRange(1, ratingCol).getA1Notation().replace(/[0-9]/g, '');
    var r = letter + '2:' + letter;
    sheet.getRange(1, headers.length + 1).setFormula(
      '={"Satisfaction level"; ARRAYFORMULA(IF(' + r + '="", "", IF(' + r + '>=9, "Excellent", IF(' + r +
      '>=7, "Very good", IF(' + r + '>=5, "Good", IF(' + r + '>=3, "Fair", "Poor"))))))}');
  }

  Logger.log('Form to answer (put this link in the app): ' + form.getPublishedUrl());
  Logger.log('Form to edit: ' + form.getEditUrl());
  Logger.log('Responses spreadsheet: ' + ss.getUrl());
}
