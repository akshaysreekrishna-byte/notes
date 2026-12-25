**Idea.** The `java.util.StringTokenizer` class splits a string into sequential tokens using single-character delimiters. For the format `protocol: // hostname [ : port ] / path [ ? searchwords ]`, passing `":/?"` as the delimiter set separates every component, while passing `true` as the third argument returns each delimiter token so optional `port` and `searchwords` fields are identified accurately.

```java
import java.util.StringTokenizer;

public class AddressTokenizer {
    public static void main(String[] args) {
        String address = "http://www.gallant.com:8080/Find?noble";
        StringTokenizer st = new StringTokenizer(address, ":/?", true);

        String protocol = st.nextToken();
        st.nextToken(); // ':'
        st.nextToken(); // '/'
        st.nextToken(); // '/'
        String hostname = st.nextToken();

        String port = "Not specified";
        String path = "";
        String searchwords = "Not specified";

        while (st.hasMoreTokens()) {
            String delim = st.nextToken();
            if (delim.equals(":") && st.hasMoreTokens()) {
                port = st.nextToken();
            } else if (delim.equals("/") && st.hasMoreTokens()) {
                String segment = st.nextToken();
                path = path.isEmpty() ? segment : path + "/" + segment;
            } else if (delim.equals("?") && st.hasMoreTokens()) {
                searchwords = st.nextToken();
            }
        }

        System.out.println("Protocol    : " + protocol);
        System.out.println("Hostname    : " + hostname);
        System.out.println("Port        : " + port);
        System.out.println("Path        : " + path);
        System.out.println("Searchwords : " + searchwords);
    }
}
```

```text
Protocol    : http
Hostname    : www.gallant.com
Port        : 8080
Path        : Find
Searchwords : noble
```

**Trace on the sample address.**

1. Calling `new StringTokenizer(address, ":/?", true)` treats `:`, `/`, and `?` as independent single-character delimiters (unlike the one-argument constructor that splits only on whitespace) and retains each delimiter character as a token.
2. The first `nextToken()` call reads `"http"` into `protocol`. The next three `nextToken()` calls consume `":"`, `"/"`, and `"/"`, and the fifth call reads `"www.gallant.com"` into `hostname`.
3. The `while (st.hasMoreTokens())` loop inspects each remaining delimiter before reading the value that follows it. First it reads `":"` and assigns `"8080"` to `port`. Next it reads `"/"` and assigns `"Find"` to `path`, appending further segments with `"/"` if a deeper path is given. Finally it reads `"?"` and assigns `"noble"` to `searchwords`.
4. Every call to `nextToken()` advances the internal cursor and decreases `countTokens()` by one until `hasMoreTokens()` returns `false`.

**Why `returnDelims` is used.** Passing `true` handles URLs where the optional port or search word is omitted, because the preceding delimiter (`:` or `?`) tells the loop which field follows. If all five components are always present, `new StringTokenizer(address, ":/?")` skips consecutive delimiters such as `://` automatically and yields all five tokens in five consecutive `nextToken()` calls.
