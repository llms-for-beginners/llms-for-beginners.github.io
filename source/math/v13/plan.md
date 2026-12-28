One thread: how does a chatbot avoid reading everything again for each new word? One chat: "why does my cat sleep all day" -> "cats rest to save energy". Everyday picture: taking notes, in a notebook or on single pages.
blue = question and chat 1, yellow = new word, purple = key, green = value and saved work, red = wasted, gray = empty or already there.
1. the chat; each new word needs all words before it, a red frame runs over all of them again. would you do that?
2. no: you take notes (letter -> notebook). what does a model write down?
3. the question from 1 stays; key and value below each word; the new word looks back; old ones never change -> KV cache. how much work does it save?
4. one row for each step, without and with the cache. what do the notes cost?
5. memory: a row of slots for our chat, then more chats. how do you share it out?
6. same rows: a whole notebook reserved for each chat, most of it empty, chat 4 has no room. what if you hand out single pages?
7. vLLM, Section 4.3, Figures 6 and 7: our 7 words in blocks of 4, table, memory; a new block only when needed. 8. in short. No other papers.
