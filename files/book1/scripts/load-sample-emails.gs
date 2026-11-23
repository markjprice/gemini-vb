/**
 * Loads the sample .eml files into the Gmail inbox of the account that runs it.
 *
 * Setup (about 3 minutes):
 *  1. Sign in to the DEMO Google account (not your own).
 *  2. In Google Drive, create a folder called  Dana-sample-emails  and upload
 *     every file from the emails folder of the sample pack into it.
 *  3. Go to https://script.google.com, create a new project, and paste this file.
 *  4. Click Services (+), add "Gmail API", and click Add.
 *  5. Select loadSampleEmails and click Run. Approve the permissions.
 *
 * Messages keep their original dates (Date header), except files whose names
 * start with "today-", which arrive with today's date. Messages that Dana
 * wrote are filed under Sent. Thread replies are grouped into one thread.
 * Run it once only; running it again creates duplicates.
 */
const FOLDER_NAME = 'Dana-sample-emails';
const PLACEHOLDER = '__DANA_EMAIL__';

function loadSampleEmails() {
  const me = Session.getActiveUser().getEmail();
  const it = DriveApp.getFoldersByName(FOLDER_NAME);
  if (!it.hasNext()) throw new Error('Folder not found: ' + FOLDER_NAME);
  const folder = it.next();
  const files = [];
  const fit = folder.getFiles();
  while (fit.hasNext()) {
    const f = fit.next();
    if (f.getName().toLowerCase().endsWith('.eml')) files.push(f);
  }
  files.sort((a, b) => a.getName().localeCompare(b.getName()));

  const threadByMsgId = {};
  files.forEach(f => {
    let text = f.getBlob().getDataAsString('UTF-8').split(PLACEHOLDER).join(me);
    const header = text.split(/\r?\n\r?\n/)[0];
    const get = name => {
      const m = header.match(new RegExp('^' + name + ':\\s*(.+)$', 'mi'));
      return m ? m[1].trim() : '';
    };
    const fromMe = get('From').toLowerCase().indexOf(me.toLowerCase()) >= 0;
    const resource = {
      raw: Utilities.base64EncodeWebSafe(Utilities.newBlob(text).getBytes()),
      labelIds: fromMe ? ['SENT'] : ['INBOX', 'UNREAD']
    };
    const refs = get('References');
    if (refs) {
      const root = refs.split(/\s+/)[0];
      if (threadByMsgId[root]) resource.threadId = threadByMsgId[root];
    }
    const opts = { internalDateSource: f.getName().indexOf('today-') === 0 ? 'receivedTime' : 'dateHeader' };
    const res = Gmail.Users.Messages.insert(resource, 'me', null, opts);
    threadByMsgId[get('Message-ID')] = res.threadId;
    Logger.log('Inserted ' + f.getName());
  });
}
