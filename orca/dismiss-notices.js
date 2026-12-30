// paste into Orca: View > Toggle Developer Tools > Console.
// marks the "Terminal shortcut handled" notices as already seen.
`worktree.quickOpen app.settings app.forceReload worktree.palette worktree.navigateUp worktree.navigateDown
workspace.create workspace.rename workspace.delete workspace.openBoard workspace.selectByIndex dashboard.toggle
view.tasks view.plugins sidebar.left.toggle sidebar.right.toggle sidebar.explorer.toggle sidebar.search.toggle
sidebar.sourceControl.toggle sidebar.checks.toggle sidebar.ports.toggle sidebar.focusWorktreeList
sidebar.projects.toggleCollapse floatingTerminal.toggle sourceControl.sendReviewNotes
zoom.in zoom.out zoom.reset worktree.history.back worktree.history.forward
tab.newTerminal tab.newAgent tab.newAgent.claude tab.newBrowser tab.newMarkdown tab.openMarkdown
tab.close tab.closeAll tab.rename tab.reopenClosed tab.nextAllTypes tab.previousAllTypes
tab.nextSameType tab.previousSameType tab.previousRecent tab.nextTerminal tab.previousTerminal tab.selectByIndex`
.split(/\s+/).forEach(id => localStorage.setItem('orca.terminalShortcutCapturedNotice.' + id, 'true'))
