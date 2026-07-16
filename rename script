for cmd in cd ls cat pwd mkdir rm cp mv grep ps top chmod chown ssh less xxd telnet nano vi ; do
    # 1. Map the 'p' version to the real underlying command
    alias "p${cmd}"="builtin ${cmd} 2>/dev/null || command ${cmd}"
    
    # 2. Disable the original command
    alias "${cmd}"="echo 'sorry, were in charge now, try again later.'"
done
