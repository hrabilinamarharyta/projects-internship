const fieldBG = document.querySelector('#gameFieldBG')
const field = document.querySelector('#gameField')
const timer = document.querySelector('#timer')
const playerName= document.querySelector('input')
const playerField = document.querySelector('#player')
const currentMetroLine = document.querySelector('#currentMetroLine')
const linesFiled = document.querySelector('#linesField')
const context = linesFiled.getContext('2d')
const metroLines = lines
let cards =[]
let currentCard = null
let canDraw = false
let numDrawnCards = 0
let currentLineEnds
let currentLine
let roundEnd = false
let currentDrawArguments
let drawnLines=[]
let line_started = null
let round = 0

const field_matrix =[]

function startGame(){
    document.querySelector("#mainMenu").style.display = "none"
    document.querySelector("#gameDIV").style.display = 'flex'
    document.querySelector("#cardsDIV").hidden = false
    document.querySelector("#drawCard").hidden = false
    document.querySelector("#timerDIV").hidden = false
    field.innerHTML = ""
    fieldBG.innerHTML = ""
    startTimer()
    drawBg()
    drawStations()

    console.log("start")
    playerField.innerText = `Player name: ${playerName.value}`
    document.querySelector("#drawCard").removeEventListener("click",displayCard)
    document.querySelector("#drawCard").addEventListener("click",displayCard)
    startRound(numDrawnCards)

}

function startRound(){
    round++
    if(round>4){return}
    numDrawnCards=0
    currentLine = chooseCurrentMetroLine()
    currentMetroLine.innerText = `Current metro line: ${currentLine.name}`
    currentMetroLine.style.color = currentLine.color
    

    const firstStation = stations_min.find(st=> st.id==currentLine.start)
    currentLineEnds =[]
    currentLineEnds = [{id:firstStation.id,x:firstStation.x*60+30,y:firstStation.y*60+30}]
    
    delegate(field,"click", "image",drawLineWithColor)
    
    cards = createCardDeck()
    document.querySelector("#cards").innerHTML=''
    console.log(cards)
    drawnLines=[]
    line_started = null
    // displayCard()

}

function chooseCurrentMetroLine(){
    let indx = Math.floor(Math.random() * metroLines.length)
    let line = metroLines[indx]
    metroLines.splice(indx,1)
    return line;
}

function createCardDeck(){
    const names = ["A","B","C","D","?"]
    const midleDeck = names.map(c => ({name:c, type:"middle"}));
    const sideDeck = names.map(c => ({name:c, type:"side"}));
    return shuffleCards(midleDeck.concat(sideDeck))
}
function shuffleCards(cards){
    let dek = cards
    let shuffled = []
    while (dek.length>0){
        let indx = Math.floor(Math.random() * dek.length)
        shuffled.push(cards.splice(indx,1)[0])
    }
    return shuffled
}

function displayCard(){
    
    if (numDrawnCards>=8){ 
        roundEnd=true
        canDraw=false
        endRound()
        return
    }
    const cardSVG = document.querySelector("#cards")
    currentCard = cards.pop()
    numDrawnCards+=1
    cardSVG.innerHTML = ''
    let cardName = currentCard.name
    let cardType = currentCard.type
    if (cardName=="?"){
        cardSVG.innerHTML = `<image x="0" y="0" width="300" height="200" href="images/Qw_${cardType}_card.png"/>`
    }else{
        cardSVG.innerHTML = `<image x="0" y="0" width="300" height="200" href="images/${cardName}_${cardType}_card.png"/>`
    }
    canDraw = true

}

function endRound(){
    canDraw = false
    if(round<4){startRound()}
}

function startTimer(){
    let time=0;
    timer.textContent = '0:00'
    setInterval(function () {
        time+=1;
        let minutes = Math.floor(time / 60)
        let seconds=time%60

        if (seconds<10)
            seconds = "0" + seconds
        timer.textContent=`${minutes}:${seconds}`}, 1000)
}

function drawBg(){
    let idd=0
    const boardWidth = document.querySelector("#gameFieldBG")
    for (let i = 0; i<10;i++){
        for(let j=0; j<10;j++){
            
            fieldBG.innerHTML+=`<image x="${i*60}" y="${j*60}" width="60" height="60" href="images/default_tile.png" id=${idd}/>`
            idd+=1
        }
    }
}

function drawStations(){

    stations_min.forEach((stant,idd)=> {
        let ref = ''

            if(stant.type=="?"){
                ref = "images/Qw_station.png"

            }else if (lines.find(l=>l.start==stant.id)){
                ref=`images/${lines.find(l=>l.start==stant.id).name}_station.png`
            }else{
                ref = `images/${stant.type}_station.png`

            }
            field.innerHTML+=`<image x="${stant.x*60}" y="${stant.y*60}" width="60" height="60" href="${ref}" id=${idd}/>`
            field_matrix.push({id:stant.id,x:stant.x*60+30,y:stant.y*60+30,type:stant.type,selected:false,num_of_connected_stations:0,line:""})
    })
}
document.querySelector("#start").addEventListener("click", startGame)

function lineInteersect(x1,y1,x2,y2){
    if ((x1.x==x2.x&&x1.y==x2.y)||(x1.x==y2.x&&x1.y==y2.y)||(y1.x==x2.x&&y1.y==x2.y)||(y1.x==y2.x&&y1.y==y2.y)){
        return false
    }
    const p1= (y1.x - x1.x)*(x2.y - x1.y)-(y1.y - x1.y)*(x2.x - x1.x)
    const p2 = (y1.x - x1.x)*(y2.y - x1.y)-(y1.y - x1.y)*(y2.x - x1.x)
    const p3 = (x2.x - y2.x)*(x1.y - y2.y)-(x2.y - y2.y)*(x1.x - y2.x)
    const p4 = (x2.x - y2.x)*(y1.y - y2.y)-(x2.y - y2.y)*(y1.x - y2.x)
    return (p1*p2<0)&&(p3*p4<0)
}
function noStationInLine(start,end,stations){
    for (const station of stations){
        if (!station.selected){
            if (!((station.x == start.x && station.y == start.y)||(station.x == end.x && station.y == end.y))){
                // const stPoint = {x:station.x,y:station.y}
                if (d(station,start,end))
                    return false
            }
        }
    }
    return true
}
function d(cur,p1,p2){

    dxc = cur.x - p1.x
    dyc = cur.y - p1.y

    dxl = p2.x - p1.x
    dyl = p2.y - p1.y

    cross = dxc * dyl - dyc * dxl
    if (cross != 0) return false
    if (Math.abs(dxl) >= Math.abs(dyl))
    return dxl > 0 ? 
        p1.x <= cur.x && cur.x <= p2.x :
        p2.x <= cur.x && cur.x <= p1.x
    else
    return dyl > 0 ? 
        p1.y <= cur.y && cur.y <= p2.y :
        p2.y <= cur.y && cur.y <= p1.y
}

function drawLine(st,e,color){
    context.lineWidth = 8
    context.strokeStyle = color
    context.beginPath()
    context.moveTo(st.x, st.y)
    context.lineTo(e.x,e.y)
    context.stroke()
}

function isValidLine(st,end){
    const dx = end.x - st.x
    const dy = end.y - st.y

    let valid= dx===0||dy===0||Math.abs(dx)==Math.abs(dy)
    let metroLinesIds = metroLines.map(line=>line.start)
    return (end.type==currentCard.name || currentCard.name=="?" ||end.type=="?")&& !metroLinesIds.includes(end.id)&&valid
}
function drawLineWithColor(e){
    if (!canDraw)return

    let color = currentLine.color
    let hightID = "id"
        
    if(e.target.matches('image')){
 
        const stID = parseInt(e.target.getAttribute('id'))
        const curSt = field_matrix.find(s=>s.id==stID)
           
        let y = curSt.y
        let x = curSt.x

        if (curSt.line !='' && curSt.line != currentLine.name) return
        if (!line_started){
            const isEnd = currentLineEnds.some(end=>end.id==stID)
            if (isEnd){
                line_started = {x:x,y:y,id:stID}
                let prevLight = document.querySelector(`#${hightID}`)

                if (prevLight){prevLight.remove()}

                curSt.selected = true            
                field.innerHTML+=`<circle r="25" cx="${x}" cy="${y}" fill="none" stroke="#4C0E5F" stroke-width="5" id="${hightID}"/>`
                
            }
            return
        }
        
            if(curSt.selected){return}
            if(!noStationInLine(line_started, {x,y},field_matrix)) return
            if(isValidLine(line_started,curSt)){
                for (const l of drawnLines){
                    if(lineInteersect(line_started,{x,y},l.start,l.end)) return
                }

                drawLine(line_started,{x,y},color)
                drawnLines.push({start:{x:line_started.x, y:line_started.y, id:line_started.id},end:{x,y, id:stID}})
                    
                field_matrix.find(st=>st.id==line_started.id).num_of_connected_stations+=1
                curSt.num_of_connected_stations +=1
                curSt.line = currentLine.name
                    
                canDraw = false
                currentLineEnds = currentLineEnds.filter(end => {return field_matrix.find(st=>end.id == st.id).num_of_connected_stations==1})
                    
                if (1== curSt.num_of_connected_stations) {
                    currentLineEnds.push({x:x,y:y,id:stID})
                }

                curSt.selected = true
                line_started = null

                let prevLight = document.querySelector(`#${hightID}`)
                if (prevLight){
                    prevLight.remove()
                }    
                
            
        }
    }
}

function delegate(parent, type, selector, handler) {
  parent.addEventListener(type, function (event) {
    const targetElement = event.target.closest(selector);
    if (this.contains(targetElement)) {
      handler.call(targetElement, event);
    }
  });
}


