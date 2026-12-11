struct TrieNode {
    std::unordered_map<char, TrieNode*> children;
    bool isStartOfWord = false;
};

class SuffixTrie {
    TrieNode* root;
public:
    SuffixTrie() : root(new TrieNode()) {}

    void insert(const string& word) {
        auto iter = root;
        for(int i = word.size() - 1; i >= 0; i--) {
            char ch = word[i];
            if (iter->children.find(ch) == iter->children.end()) {
                iter->children[ch] = new TrieNode();
            }
            iter = iter->children[ch];
        }
        iter->isStartOfWord = true;
    }
    
    bool searchAlongSuffix(const string& suffix) {
        auto iter = root;
        for(int i = suffix.size() - 1; i >= 0; i--) {
            char ch = suffix[i];
            if (iter->children.find(ch) == iter->children.end()) {
                return false;
            }
            iter = iter->children[ch];
            if(iter->isStartOfWord) {
                return true;
            }
        }
        return false;
    }
};


class StreamChecker {
    SuffixTrie trie;
    string stream = "";
public:
    StreamChecker(vector<string>& words) {
        for(const string& str: words) {
            trie.insert(str);
        }
    }
    
    bool query(char letter) {
        stream += letter;
        return trie.searchAlongSuffix(stream);
    }
};

/**
 * Your StreamChecker object will be instantiated and called as such:
 * StreamChecker* obj = new StreamChecker(words);
 * bool param_1 = obj->query(letter);
 */