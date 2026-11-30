const {execFileSync}=require('node:child_process');
const cli=process.env.AWS_CLI_PATH||'C:\\Program Files\\Amazon\\AWSCLIV2\\aws.exe';
const apiId=process.argv[2]||'6yz0849c5c';
function aws(action,args=[]){
 const text=execFileSync(cli,['apigatewayv2',action,'--api-id',apiId,...args,'--region','us-east-1','--output','json','--no-cli-pager'],{encoding:'utf8',stdio:['ignore','pipe','pipe']});
 return text.trim()?JSON.parse(text):{};
}
try{
 const routes=aws('get-routes').Items;
 const base=routes.find(r=>r.RouteKey==='GET /api/catalog/spare-parts');
 if(!base || base.AuthorizationType!=='JWT' || !base.AuthorizerId || !base.Target || !base.AuthorizationScopes?.includes('access_as_user'))throw Error('Existing catalog route does not have the expected JWT configuration');
 const existing=routes.find(r=>r.RouteKey==='GET /api/catalog/technicians');
 const args=['--route-key','GET /api/catalog/technicians','--target',base.Target,'--authorization-type','JWT','--authorizer-id',base.AuthorizerId,'--authorization-scopes',...base.AuthorizationScopes];
 if(existing)aws('update-route',['--route-id',existing.RouteId,...args]);
 else aws('create-route',args);
 const result=aws('get-routes').Items.find(r=>r.RouteKey==='GET /api/catalog/technicians');
 if(result.AuthorizationType!=='JWT'||result.Target!==base.Target)throw Error('Route readback does not match requested configuration');
 console.log(JSON.stringify(result,null,2));
}catch(error){console.error(error.stderr?.toString()||error.message);process.exitCode=1;}
