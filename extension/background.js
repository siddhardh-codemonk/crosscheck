chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "crosscheck",
    title: "CrossCheck this text",
    contexts: ["selection"]
  });
});

chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId === "crosscheck") {
    chrome.storage.local.set({ 
      selectedText: info.selectionText,
      pageUrl: tab.url 
    });
    chrome.action.openPopup();
  }
});